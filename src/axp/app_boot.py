from axp.apl.ld_pot import ld_pot
from axp.apl.ld_dmap import ld_dmap
from axp.apl.ld_rsk import ld_rsk


def app_boot() -> dict:
    return {
        "pot": ld_pot(),
        "dmap": ld_dmap(),
        "rsk": ld_rsk(),
    }


if __name__ == "__main__":
    data = app_boot()
    print("boot ok")
    print(sorted(data.keys()))
