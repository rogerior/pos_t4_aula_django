from rest_framework import serializers
from api.models import Empresa


class EmpresaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Empresa
        fields = ["id", "nome", "telefone"]


class SomaSerializer(serializers.Serializer):
    numero1 = serializers.IntegerField()
    numero2 = serializers.IntegerField()
