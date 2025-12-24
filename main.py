from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from router import products, users, orders, reviews, analytics, favorites, cart, agent

app = FastAPI(title="Retail Analytics API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development; refine for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(products.router)
app.include_router(users.router)
app.include_router(orders.router)
app.include_router(reviews.router)
app.include_router(analytics.router)
app.include_router(favorites.router)
app.include_router(cart.router)
app.include_router(agent.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Retail Analytics API"}

print("\n" + "="*50)
print("Retail Analytics API is starting!")
print("Swagger UI: http://localhost:5001/docs")
print("ReDoc:      http://localhost:5001/redoc")
print("="*50 + "\n")
