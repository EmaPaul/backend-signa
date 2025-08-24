from django.urls import path, include
from rest_framework.documentation import include_docs_urls
from rest_framework import routers
from marcas import views

#api version
router = routers.DefaultRouter()
router.register(r'marcas',views.MarcaView)

urlpatterns= [
    path("apiMarca/",include(router.urls)),
    path('docs/', include_docs_urls(title="Marcas API"))
]