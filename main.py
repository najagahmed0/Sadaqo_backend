from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from api.auth import router as auth_router
from api.users import router as users_router
from api.person_in_need import router as person_in_need_router
from api.donations import router as donations_router
from api.aid_distribution import router as aid_distribution_router
from api.campaigns import router as campaigns_router
from api.admin_users import router as admin_users_router




app = FastAPI(title="Horn of Charity")

# Include routers AFTER app is created
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(person_in_need_router)
app.include_router(donations_router)
app.include_router(aid_distribution_router)
app.include_router(campaigns_router)
app.include_router(admin_users_router)



@app.get("/")
def root():
    return {"status": "Horn of Charity API running"}
