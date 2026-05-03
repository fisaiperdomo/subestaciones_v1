import math
from typing import Optional, Tuple

def calc_ig(Ia, Ib, Ic) -> Optional[float]:
    try:
        Ia_f, Ib_f, Ic_f = float(Ia), float(Ib), float(Ic)
    except (TypeError, ValueError):
        return None
    val = (Ia_f*Ia_f + Ib_f*Ib_f + Ic_f*Ic_f) - (Ia_f*Ib_f + Ib_f*Ic_f + Ic_f*Ia_f)
    if val <= 0:
        return 0.0
    return round(math.sqrt(val), 6)

def convert_meter(value_meter, factor) -> Optional[float]:
    try:
        return float(value_meter) * float(factor)
    except (TypeError, ValueError):
        return None

def compute_diff_pct(value_relay, converted_meter) -> Tuple[Optional[float], bool]:
    try:
        v_rel = float(value_relay)
        v_conv = float(converted_meter)
    except (TypeError, ValueError):
        return None, False
    if v_conv == 0:
        return None, False
    diff_pct = abs((v_rel - v_conv) / v_conv) * 100.0
    return round(diff_pct, 3), diff_pct > 5.0
