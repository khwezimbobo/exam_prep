from rest_framework import serializers
from .models import berth

class BerthSerializers(serializers.ModelSerializer):
    class Meta():
        model = berth
        fields = '__all__'
        read_only_fields = ['created_at', 'id', 'organization']

        def validate_manifest_ref(self, value):
            if berth.objects.filter(manifest_ref=value).exists():
                raise serializers.ValidationError(
                    'manifest ref must be unique'
                )
            return value

        def validate_cargo_tonnage(self, value):
            if value < 0:
                raise serializers.ValidationError(
                    'cargo tonnage must be postive'
                )
            return value

        def berth_utilization_pct(self, value):
            if 0 <= value <= 100:
                return value
            raise serializers.ValidationError(
                'berth utilization percentage must be between 0 and 100'
            )

        def booking_status(self, value):
            if ["SCHEDULED", "DOCKED", "CLEARED"].__contains__(value):
                return value
            raise serializers.ValidationError(
                'booking status must be one of the three values'
            )
