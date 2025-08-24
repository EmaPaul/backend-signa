from rest_framework import viewsets
from .serializer import MarcasSerializer
from .models import Marca

# Create your views here.
class MarcaView(viewsets.ModelViewSet):
    serializer_class= MarcasSerializer
    queryset = Marca.objects.all()