"""Free-space RF link budget; no terrain, fading or interference model."""
from math import isfinite, log10


def free_space_loss_db(distance_m: float, frequency_hz: float) -> float:
    """Return Friis free-space path loss in dB using SI units."""
    if not all(isfinite(x) and x > 0 for x in (distance_m, frequency_hz)):
        raise ValueError('Distance and frequency must be finite and positive')
    return 20 * (log10(distance_m) + log10(frequency_hz) + log10(4 * 3.141592653589793 / 299792458))


def link_margin_db(tx_dbm: float, tx_gain_dbi: float, rx_gain_dbi: float,
                   path_loss_db: float, other_loss_db: float,
                   sensitivity_dbm: float) -> float:
    """Return received power minus receiver sensitivity, in dB."""
    values = (tx_dbm, tx_gain_dbi, rx_gain_dbi, path_loss_db, other_loss_db, sensitivity_dbm)
    if not all(map(isfinite, values)) or other_loss_db < 0:
        raise ValueError('Inputs must be finite; other loss must be nonnegative')
    return tx_dbm + tx_gain_dbi + rx_gain_dbi - path_loss_db - other_loss_db - sensitivity_dbm
