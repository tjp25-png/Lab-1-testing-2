from my_logger import log

def test_coeff(cf, rts):

    if rts:
        single_rt_flag = type(rts) == tuple and len(rts) == 1

        try:
            if single_rt_flag:
                r1, r2 = rts[0], 0
            else:
                r1, r2 = rts[0], rts[1]

        except Exception as e:
            err_log = f"{rts} {cf} {type(rts)}, {e}"
            print(err_log)
            log.error(err_log)
            exit()

        try:
            a, b, c = cf

            # force numeric validation
            _ = a + b + c

        except Exception as e:
            err_log = f"{cf}, {e}"
            print(err_log)
            log.error(err_log)
            exit()

        discriminant = (b ** 2) - (4 * a * c)

        if single_rt_flag and discriminant != 0:
            log.error(
                f"discriminant should be 0 for single root abc={cf}, roots={rts}"
            )

        elif not single_rt_flag and discriminant < 0:
            log.error(
                f"discriminant should be >0 for double root abc={cf}, roots={rts}"
            )

        else:
            return cf, True

    return cf, False