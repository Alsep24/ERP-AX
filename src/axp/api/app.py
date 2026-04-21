from fastapi import FastAPI

from axp.api.rt_hlth import rt as rt_hlth
from axp.api.rt_sal import rt as rt_sal
from axp.api.rt_inv import rt as rt_inv
from axp.api.rt_fis import rt as rt_fis


app = FastAPI(title="axp api min")

app.include_router(rt_hlth)
app.include_router(rt_sal)
app.include_router(rt_inv)
app.include_router(rt_fis)
