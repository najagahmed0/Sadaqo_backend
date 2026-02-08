 # Sadaqo API Contract

## Authentication
- POST /auth/login
- Uses OAuth2 Password flow
- Returns JWT access token

## Roles
- admin
- staff
- donor

## Role Permissions

### Admin
- Create users
- Change user roles
- View all users

### Staff
- Create campaigns
- Create people-in-need
- View people-in-need

### Donor
- Create donations
- View own donations

---

## Endpoints

### Auth
POST /auth/login

### Users (Admin only)
POST /admin/users/
PATCH /admin/users/{user_id}/role

### Campaigns
POST /campaigns/
GET /campaigns/

### People In Need
POST /people-in-need/
GET /people-in-need/

### Donations
POST /donations/
GET /donations/me

## Response Rules
- 401 = not logged in
- 403 = no permission
- 422 = validation error
- 201 = created
- 200 = success

## Frontend Rules
- Frontend must NEVER assume permissions
- Frontend must hide buttons based on role
- Frontend must follow this contract exactly

