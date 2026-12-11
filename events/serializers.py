
from rest_framework import serializers
from .models import Event


class EventSerializer(serializers.ModelSerializer):

    class Meta:
        model = Event
        fields = ["eid", "type", "payload", "status",
                  "attempt_count", "last_error"]

        eid = serializers.CharField(validators=[])

    def validate_eid(self, value):
        if not value.strip():
            raise serializers.ValidationError("ID cannot be empty")
        return value

    def validate_type(self, value):
        if not value.strip():
            raise serializers.ValidationError("Type cannot be empty")
        return value

    def validate_payload(self, value):
        if not isinstance(value, dict):
            raise serializers.ValidationError(
                "Payload must be an object"
            )
        return value
