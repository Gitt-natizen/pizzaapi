from django import views
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from .views import PizzaListApi, PizzaDetailApi
# from django.views import PizzaListApi, PizzaDetailApi

urlpatterns = [
    # path("admin/", admin.site.urls),
    # path("api/", include("pizzas.urls")),
    path("pizzas/", PizzaListApi.as_view(), name="pizza-list"),
    # path("pizzas/", views.PizzaListView.as_view(), name="pizza-list"),
    path("pizzas/<int:pk>/", PizzaDetailApi.as_view(), name="pizza-detail"),

    # path("orders/", views.OrderListCreateView.as_view(), name="order-list-create"),
    # path("orders/<int:pk>/", views.OrderDetailView.as_view(), name="order-detail"),
    # ADMIN
    # path("admin/", admin.site.urls),
    # API
    #path("api/", include("pizzaapi.urls")),
 
    # Pages client
    path(
        "",
        TemplateView.as_view(
            template_name="index.html"
        ),
        name="home"
    ),

    path(
        "pizza.html",
        TemplateView.as_view(
            template_name="pizza.html"
        ),
        name="pizza-detail"
    ),
]
