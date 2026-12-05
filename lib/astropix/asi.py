"""Driving the camera: one exposure at a time.

`asi.py` is to the camera what `fits.py` is to a file.  It moves device state
and bytes, and it interprets no pixel: every statistic on what comes back
belongs to `stats.py`.  White balance is the clearest case of that split --
`neutralise_white_balance` sets the control and reads it back, which is a
device operation, but the *evidence* that it took is a modal step of 16 in the
pixels (L01), and that lives in `stats.value_step` where the pixels are.

**No loops over frames** (CLAUDE.md).  `capture` takes one exposure and
returns.  A gain sweep is orchestration and belongs in the notebook that runs
it.  The one loop here is `cool_to`, which polls a thermometer and not frames,
and which is here rather than in a notebook because the settle band and the
settle duration are thresholds -- physics, not orchestration.

**Controls are resolved by name, from the camera itself.**  Not from module
constants, for two reasons.  The SDK's own naming has already cost a session:
the cooler duty control is `CoolPowerPerc`, not `CoolerPowerPerc`, and a lookup
on the wrong name returned a hard 0 forever while the cooler was working
perfectly (L03).  Reading the list back turns that into a KeyError that prints
the names the camera actually has.  And every control carries its own
`MinValue`/`MaxValue`, so the gain range is *read* rather than assumed -- the
retired project assumed 0-400 and the range is 0-600 (L05).

**Nothing here rescales a pixel.**  The camera writes 12-bit values shifted
into a 16-bit container and that is what reaches disk, untouched, so that
`stats.frame_features` can run its `% 16` check on evidence rather than on
something this module already normalised (CLAUDE.md, the units rule).
"""

from __future__ import annotations

import datetime as _dt
import pathlib
import time

import numpy as np

from . import fits

# --- the rig (CLAUDE.md) -----------------------------------------------------
# Anchored at the repo, not at the working directory.  A notebook runs from
# `rig/notebooks/` and a probe from wherever it was written, and a relative path
# here fails in both -- as a swallowed load error and an AttributeError three
# frames deep, which is the least informative way this can possibly break.
SDK_DLL = pathlib.Path(__file__).resolve().parents[1] / "vendor" / "zwo-asi-sdk" / "ASICamera2.dll"
SETPOINT_C = -10.0        # every bench run and the model's first pass
RAW16 = 2                 # ASI_IMG_RAW16; resolved from the SDK when there is one
EXP_WORKING = 1           # ASI_EXP_WORKING: the exposure is still running
EXP_SUCCESS = 2           # ASI_EXP_SUCCESS: data is waiting to be read out

# --- cooling thresholds (L03, L04) -------------------------------------------
# The sensor reports in steps of 0.5 C -- measured, not assumed: every reading
# in a 589-second cool-down from 14 C was a multiple of 0.5.  So this band is
# exactly one quantiser step, admitting the three codes either side of setpoint,
# and a tighter one would be unsatisfiable except at the exact code.  The number
# it guards against is the archive's 2,132 frames more than 1 C off setpoint.
BAND_C = 0.5
# 600 s here was buying protection against a ring this TEC does not have.
# Measured 2026-08-28, `data/session01/cooldown.csv`: first in-band reading at
# 571 s and *zero* excursions in the 600 s that followed -- the approach is
# monotonic, -9.5 for 40 s and then -10.0 flat.  30 s does release at the warm
# edge (-9.5, duty still climbing 64 -> 67%), which on its own is how a sweep
# starts warm; what makes it safe is RECOVER_S below, which turns that release
# into a few seconds of holding rather than a whole block shot off setpoint.
SETTLE_S = 30.0
# Continuous in-band time before a held capture run resumes.  Short on purpose:
# this is not a cool-down, it is waiting out the sensor self-heating that
# ~9 fps of readout causes, and the loop that waits keeps shooting so the
# cooler is never allowed to wind back down to its idle duty.
RECOVER_S = 10.0
TREND_S = 60.0            # falling after a minute is the only cooler test that works
TREND_MIN_FALL_C = 1.0    # ~3 C/min from ambient, so a minute is a wide margin

# --- judging a cold setpoint before an arm is spent on it --------------------
# Settling is not holding, and session 07 paid an evening for the difference.
# Its gate let an unloaded settle through on a 90% duty bar; the trace it left,
# `data/session07/cooldown_gate2_probe.csv`, shows the cooler had stopped at
# -19.5 C on 86% duty *still climbing*, never reaching -20.0 at all.  The gate
# passed.  Twenty-five minutes into the cold arm the sensor drifted to -18.0 C
# and never came back, and the session ended with two of its three arms unshot.
#
# Two things were wrong with judging it that way.  It judged an *idle* cooler,
# and what runs out over an arm is not the TEC's instantaneous pull but the
# camera body's ability to shed the heat the TEC moves into it -- which only
# appears once the body has soaked, so no instantaneous reading can predict it.
# And it accepted the warm edge of `BAND_C`.  That band is the right tolerance
# for *accepting a frame*, where the sensor's 0.5 C quantiser is the whole
# story; it is the wrong one for *judging a cooler*, because a TEC that cannot
# reach the setpoint at all has already reported its limit.
#
# So a cold setpoint is judged under the load its arm will run, on three things
# at once.  None of these three is a measured constant -- they are where the
# gate is set, and this reasoning is their provenance.
SOAK_S = 600.0            # loaded hold before the gate will believe a setpoint
SOAK_DUTY_MAX_PCT = 75    # duty at the soak's end; 86 cleared the old bar and lost the arm
# The camera reports duty as an integer percent, so three points is the
# smallest climb that cannot be read as quantiser noise.  A cooler in
# equilibrium shows none at all.
SOAK_DUTY_RISE_MAX = 3


def judge_cold_soak(trace, setpoint, *, duty_max=SOAK_DUTY_MAX_PCT,
                    rise_max=SOAK_DUTY_RISE_MAX):
    """Verdict on a loaded soak at `setpoint`: `(ok, reason)`, reason empty when ok.

    `trace` is `cool_to`'s shape -- `[(elapsed_s, temp_C, duty_pct), ...]` --
    but taken *while frames are being shot*, because an idle soak tests the
    wrong thing (see above).  Three questions, and the first is the one the
    duty bar on its own could not ask:

    1. Did the sensor ever sit warmer than the setpoint?  Not warmer than the
       band -- warmer than the *setpoint*.  On a sensor quantised to 0.5 C that
       is exactly "every reading was -20.0 or colder", and a cooler with real
       headroom passes it flat.
    2. Is the duty at the end of the soak under `duty_max`?
    3. Is the duty flat?  Judged across the soak's own second half, so a cooler
       still finishing its approach is not mistaken for one losing ground.

    Readings the camera did not report are dropped (L03), and a trace with
    nothing left of it fails rather than passes: a gate that cannot see is not
    a gate that has been cleared.
    """
    seen = [(e, t, d) for e, t, d in trace if t is not None and d is not None]
    if not seen:
        return False, ("the soak reported no temperature at all -- the cooler is off, and a "
                       "blind gate does not pass (L03)")

    warmest = max(t for _, t, _ in seen)
    if warmest > setpoint:
        return False, (f"the soak sat at {warmest:.1f} C, warmer than the {setpoint:.1f} C "
                       f"asked for: the TEC is at its limit, and the warm edge of the "
                       f"+/-{BAND_C} C band is not the setpoint")

    duty_end = seen[-1][2]
    if duty_end > duty_max:
        return False, (f"the soak ended at {duty_end}% duty, over the {duty_max}% bar -- "
                       "there is no headroom left for the body to go on soaking")

    half = seen[len(seen) // 2:]
    duty_floor = min(d for _, _, d in half)
    rise = half[-1][2] - duty_floor
    if rise > rise_max:
        return False, (f"duty climbed {rise} points across the soak's second half "
                       f"({duty_floor} -> {half[-1][2]}%), over the {rise_max}-point bar: "
                       "the cooler is still losing ground, not holding")

    return True, ""

NEUTRAL_WB = 50           # the camera ships WB_R=55, WB_B=75, applied to RAW16 (L01)

# How long past the requested exposure a frame is allowed to take before the
# wait is called a fault.  The binding's own `capture` polls `while status ==
# WORKING` with no bound at all, which is survivable at the sub-second
# exposures sessions 01 and 02 used and is not survivable at 600 s: a USB stall
# at 3 a.m. becomes a notebook that is still polling at breakfast, with the
# night gone and nothing written.  Generous on purpose -- this is a deadlock
# detector, not a performance budget, and a frame that is merely slow must not
# trip it.
EXPOSURE_TIMEOUT_FACTOR = 2.0
EXPOSURE_TIMEOUT_SLACK_S = 30.0   # readout and USB transfer of a full frame
EXPOSURE_POLL_S = 0.05            # 12,000 wakeups over a 600 s dark, not 60,000


class Rig:
    """One open camera, plus its control table.

    A thin handle rather than a wrapper: it exists because the control table is
    a USB round trip that would otherwise be paid on every set, and because
    range checking wants the table anyway.
    """

    def __init__(self, cam, raw16=RAW16):
        self.cam = cam
        self.raw16 = raw16
        self.controls = cam.get_controls()

    # --- controls ---------------------------------------------------------
    def _control(self, name):
        try:
            return self.controls[name]
        except KeyError:
            raise KeyError(
                f"no control named {name!r}; this camera reports "
                f"{sorted(self.controls)}"
            ) from None

    def get(self, name):
        """The control's current value, as the camera reports it."""
        value = self.cam.get_control_value(self._control(name)["ControlType"])
        return value[0] if isinstance(value, (tuple, list)) else value

    def set(self, name, value, verify=True):
        """Set a control, range-checked against its own limits, and read back.

        The readback is not paranoia.  A control that silently clamps turns a
        sweep into a set of frames whose headers disagree with the hardware
        that made them, and every number derived from them is then wrong in a
        way no later analysis can detect.  Better to stop at 2 a.m. with both
        numbers printed.
        """
        c = self._control(name)
        lo, hi = c["MinValue"], c["MaxValue"]
        if not lo <= value <= hi:
            raise ValueError(f"{name}={value} outside the camera's own range {lo}..{hi}")
        self.cam.set_control_value(c["ControlType"], int(value))
        if verify:
            got = self.get(name)
            if got != int(value):
                raise RuntimeError(f"{name} set to {int(value)} but reads back {got}")
        return self

    def range(self, name):
        """`(min, max)` for a control -- L05's "read the gain range from the SDK"."""
        c = self._control(name)
        return c["MinValue"], c["MaxValue"]

    def min_exposure_s(self):
        """The shortest exposure this camera takes.  Bias frames use it, and the
        protocol requires the value be recorded rather than assumed."""
        return self.range("Exposure")[0] / 1e6

    def close(self):
        """Release the camera, once.  **This drops the cooler.**

        Idempotent, and that is a bug fix rather than a nicety: see `_Camera`.

        Measured on 2026-08-28: set `CoolerOn = 1`, close, reopen, and it reads
        0 -- while `Gain` and `Offset` come back exactly as they were left.
        Control values live in the camera; the TEC is tied to the open session.
        So a run cools and captures in one process or not at all, and "it should
        still be cold from last time" is never true.  Nothing contradicts that
        belief on its own, either: with the cooler off the sensor reports a flat
        0, which `temperature` reports as None rather than as a measurement.
        """
        if not getattr(self.cam, "closed", False):
            self.cam.close()


def _camera_class(zwoasi):
    """`zwoasi.Camera`, with the one thing about it that closes a live camera fixed.

    The binding's `Camera.close` calls `ASICloseCamera(self.id)` unconditionally
    and its `__del__` calls `close`.  The SDK addresses cameras by *index*, not
    by handle, so a dead Python object closes whatever is currently open on
    index 0 -- including a camera opened seconds ago by someone else.

    That is not hypothetical; it is how session 02's ladder died.  The notebook
    closed the scout's rig, worked on warm, then rebound `rig = open_camera()`.
    Python evaluates the right-hand side first, so the new camera was opened,
    the name rebound, the old `Rig` dropped to zero references, and its
    destructor closed index 0 -- the new camera.  `get_controls` had already
    run, so the failure surfaced one line later as `ZWO_IOError: Camera closed`
    on the *first* control read, with a rig that had never been usable.

    Guarding `close` on the flag the binding already maintains makes the
    destructor of a closed camera a no-op, which is what it was always meant
    to be.
    """

    class _Camera(zwoasi.Camera):
        def close(self):
            if not getattr(self, "closed", True):
                super().close()

    return _Camera


def open_camera(index=0, dll=SDK_DLL, raw16=None):
    """Open the camera, or explain which of the two failures this is (L02).

    ZWO ship the driver and the SDK as separate downloads, and the SDK alone
    gives the state where `init()` succeeds and no camera is found.  The
    ASIAIR is the other cause: powered on with the camera attached it claims
    the USB device exclusively, and the PC sees nothing regardless of drivers.
    Both present identically as zero cameras, so the message names both.
    """
    import zwoasi

    if not pathlib.Path(dll).exists():
        raise RuntimeError(f"no ASI SDK at {dll} -- the DLL is vendored in this "
                           "repo, so this means the path is wrong, not that the "
                           "SDK is missing")
    try:
        zwoasi.init(str(dll))
    except Exception:
        # `init` returns early and harmlessly when the library is already
        # loaded, which is the common case in a notebook.  Everything else is
        # swallowed here and caught on the next line instead: `zwolib` is the
        # thing that has to be true, and checking it directly cannot be fooled
        # by which exception type this version of the binding happens to raise.
        pass
    if getattr(zwoasi, "zwolib", None) is None:
        raise RuntimeError(f"the ASI SDK at {dll} did not load; on Windows this "
                           "is usually a 32/64-bit mismatch with the interpreter")
    if zwoasi.get_num_cameras() == 0:
        raise RuntimeError(
            "no ASI camera found.  Either the Windows *driver* is missing (the "
            "SDK alone is not enough -- check Get-PnpDevice for VID_03C3), or "
            "the ASIAIR is powered on and holding the camera over USB (L02)"
        )
    return Rig(_camera_class(zwoasi)(index),
               raw16=raw16 if raw16 is not None else getattr(zwoasi, "ASI_IMG_RAW16", RAW16))


def neutralise_white_balance(rig):
    """Set WB_R and WB_B to 50 and confirm the camera took it (L01).

    The camera ships 55/75 and applies them to RAW16 *before* the data reaches
    us, which inflated read noise by ~17% at every gain in the retired project.
    This is half the check.  The other half is in the pixels -- the modal step
    between adjacent values must be 16 on all four planes -- and it is a gate
    in `rig/protocols/01-bias-sweep.md`, run through `stats.value_step`, because a
    setting that reads back correctly is not proof that the pipeline honoured it.
    """
    for name in ("WB_R", "WB_B"):
        rig.set(name, NEUTRAL_WB)
    return rig


def set_roi(rig, x, y, w, h):
    """Set the region of interest, with the two guards that matter (L05).

    Even origin and extent, or the Bayer phase shifts and `spatial.split` hands
    back the wrong plane under the right name -- a failure with no symptom
    except numbers that are quietly about a different colour.  Width divisible
    by 8 is the SDK's own transfer constraint.
    """
    if any(v % 2 for v in (x, y, w, h)):
        raise ValueError(f"ROI ({x},{y},{w},{h}) must be even throughout, "
                         "or the Bayer phase shifts (L05)")
    if w % 8:
        raise ValueError(f"ROI width {w} must be a multiple of 8 for the ASI transfer")
    rig.cam.set_roi(start_x=x, start_y=y, width=w, height=h, image_type=rig.raw16)
    return rig


def configure(rig, *, gain=None, offset=None, roi=None):
    """Apply the settings one block of a sweep holds fixed."""
    if roi is not None:
        set_roi(rig, *roi)
    if gain is not None:
        rig.set("Gain", gain)
    if offset is not None:
        rig.set("Offset", offset)
    return rig


def temperature(rig):
    """Sensor temperature in C, or None when the camera is not reporting one.

    `ASI_TEMPERATURE` reads a flat 0 on an idle camera and an exposure does not
    wake it (L03).  Zero is also a perfectly legitimate temperature, so the two
    cannot be told apart from the number alone -- with the cooler off, a reading
    of 0 is reported as None rather than as a measurement.  Nothing downstream
    may treat "not reported" as a temperature, which is exactly what the
    retired project's hard 0 did.
    """
    raw = rig.get("Temperature") / 10.0
    if raw == 0.0 and not rig.get("CoolerOn"):
        return None
    return raw


def cool_to(rig, setpoint=SETPOINT_C, *, band=BAND_C, settle_s=SETTLE_S,
            timeout_s=1800.0, poll_s=1.0, log=None,
            _sleep=time.sleep, _now=time.monotonic):
    """Cool, and return only once the temperature has *stayed* in band (L04).

    Two failures this guards against.  A TEC can overshoot and ring, so the
    first touch of the setpoint need not be the end of a swing -- the settle
    window requires `settle_s` of *continuous* in-band readings and restarts
    the clock on any excursion.  This one measurably does not ring (see
    `SETTLE_S` above), which is why the window is 30 s and not the 600 s that
    a ringing cooler would need; the mechanism stays because the next camera,
    or this one in a warmer room, is not covered by one night's trace.  And a
    hard-killed process leaves the
    TEC latched off until the 12 V is physically replugged (L03), which looks
    exactly like a slow cool; the trend test catches it in a minute, because
    diagnosing a cooler by its duty cycle is what does not work.

    Returns the trace as `[(elapsed_s, temp_C, duty_pct), ...]` -- the session
    record wants the curve, and L04's own advice is that the curve is the answer.

    `log` is called with each reading as it is taken.  Returning the trace at
    the end is not enough: a cool-down runs for ten minutes or more, and a run
    that shows nothing until it finishes cannot be watched, cannot be judged
    early, and loses everything if it is interrupted.  Worse, the reading is
    only observable *while we are the ones cooling* -- switch the cooler off
    and `Temperature` returns to a flat 0 (L03), taking the answer with it.
    """
    rig.set("TargetTemp", int(round(setpoint)), verify=False)
    rig.set("CoolerOn", 1, verify=False)

    t0 = _now()
    trace, start_temp, in_band_since = [], None, None
    while True:
        elapsed = _now() - t0
        temp = temperature(rig)
        reading = (elapsed, temp, rig.get("CoolPowerPerc"))
        trace.append(reading)
        if log is not None:
            log(*reading)

        if temp is not None:
            if start_temp is None:
                start_temp = temp
            # Only a camera that has somewhere to fall from can be judged on
            # falling; one already near setpoint is not evidence of anything.
            if (elapsed >= TREND_S and start_temp > setpoint + 2 * band
                    and temp > start_temp - TREND_MIN_FALL_C):
                raise RuntimeError(
                    f"temperature has not fallen ({start_temp:.1f} -> {temp:.1f} C "
                    f"in {elapsed:.0f} s): the TEC is latched off.  Power-cycle "
                    "the 12 V, do not debug it (L03)")
            if abs(temp - setpoint) <= band:
                in_band_since = elapsed if in_band_since is None else in_band_since
                if elapsed - in_band_since >= settle_s:
                    return trace
            else:
                in_band_since = None

        if elapsed > timeout_s:
            raise TimeoutError(
                f"not settled at {setpoint} C +/-{band} within {timeout_s:.0f} s "
                f"(last reading {temp})")
        _sleep(poll_s)


def _expose(rig, exposure_s, *, _sleep=time.sleep, _now=time.monotonic):
    """Run one exposure to completion, or raise rather than wait forever.

    This replaces the binding's `Camera.capture`, and the only thing it adds is
    a deadline (see `EXPOSURE_TIMEOUT_FACTOR`).  Everything else is the same
    three SDK calls in the same order; the reshape is narrower only because
    this project shoots RAW16 and nothing else, which `set_roi` enforces.

    The failure it exists for is silent: a stalled exposure leaves the status
    at WORKING forever, so an unbounded poll reports nothing, logs nothing and
    never returns.  A `TimeoutError` names the exposure that hung, which turns
    a lost night into a lost frame.
    """
    deadline = _now() + EXPOSURE_TIMEOUT_FACTOR * exposure_s + EXPOSURE_TIMEOUT_SLACK_S
    rig.cam.start_exposure()
    while rig.cam.get_exposure_status() == EXP_WORKING:
        if _now() > deadline:
            rig.cam.stop_exposure()
            raise TimeoutError(
                f"a {exposure_s:g} s exposure was still WORKING after "
                f"{EXPOSURE_TIMEOUT_FACTOR * exposure_s + EXPOSURE_TIMEOUT_SLACK_S:g} s.  "
                "The camera has stalled; the exposure was stopped.  Retake the "
                "frame -- do not widen the timeout to make this go away"
            )
        _sleep(EXPOSURE_POLL_S)

    status = rig.cam.get_exposure_status()
    if status != EXP_SUCCESS:
        raise RuntimeError(f"exposure failed with status {status}, not {EXP_SUCCESS} "
                           "(SUCCESS); the frame does not exist and must be retaken")

    width, height, _bins, image_type = rig.cam.get_roi_format()
    if image_type != rig.raw16:
        raise RuntimeError(f"camera is in image type {image_type}, not RAW16 "
                           f"({rig.raw16}); nothing else preserves the 12-bit "
                           "value this project measures (CLAUDE.md, units)")
    data = rig.cam.get_data_after_exposure()
    return np.frombuffer(data, dtype=np.uint16).reshape(height, width)


def capture(rig, exposure_s, imagetyp="BIAS"):
    """One exposure.  Returns `(mosaic, header)` -- pixels, and what the camera
    says it just did.

    The header is read back from the controls *after* the exposure rather than
    composed from what was asked for, so a frame carries the settings that made
    it.  That is the same trust boundary the archive taught (`CLAUDE.md`):
    capture settings are trusted, the type label is not -- and `imagetyp` is
    passed through only because FITS convention expects the card, never as
    evidence of anything.
    """
    rig.set("Exposure", int(round(exposure_s * 1e6)))
    date_obs = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]
    mosaic = _expose(rig, exposure_s)
    temp = temperature(rig)
    header = {
        "IMAGETYP": imagetyp,
        "EXPTIME": rig.get("Exposure") / 1e6,
        "GAIN": rig.get("Gain"),
        "OFFSET": rig.get("Offset"),
        "SET-TEMP": rig.get("TargetTemp"),
        "CCD-TEMP": temp,
        "DATE-OBS": date_obs,
        "BAYERPAT": "RGGB",
        "XBINNING": 1,
        "INSTRUME": fits.RIG_INSTRUME,
        "CREATOR": "astropix.asi",
    }
    return mosaic, header
