import hashlib
from rest_framework import serializers
from .models import Claim


class ClaimSerializer(serializers.ModelSerializer):
    class Meta:
        model = Claim
        fields = '__all__'
        read_only_fields = ['owner', 'status', 'invoice_hash']

    def validate(self, data):
        pet = data['pet']
        invoice = data.get('invoice')
        invoice_date = data['invoice_date']
        event_date = data['date_of_event']

        # Coverage validation
        if not (pet.coverage_start <= invoice_date <= pet.coverage_end):
            raise serializers.ValidationError("Invoice date outside coverage period")

        if not (pet.coverage_start <= event_date <= pet.coverage_end):
            raise serializers.ValidationError("Event date outside coverage period")

        # Only check duplicates IF invoice exists
        if invoice:
            file_content = invoice.read()
            file_hash = hashlib.sha256(file_content).hexdigest()
            invoice.seek(0)

            if Claim.objects.filter(invoice_hash=file_hash).exists():
                raise serializers.ValidationError("Duplicate invoice detected")

            self.context['invoice_hash'] = file_hash

        return data

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        validated_data['status'] = 'PROCESSING'
    
        # Only assign hash if exists
        invoice_hash = self.context.get('invoice_hash')
        if invoice_hash:
            validated_data['invoice_hash'] = invoice_hash
    
        return super().create(validated_data)