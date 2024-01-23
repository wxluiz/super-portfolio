from rest_framework import serializers
from .models import Profile, Project, Certificate, CertifyingInstitution


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = "__all__"


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = "__all__"


class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = "__all__"


class CertificateIdName(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = ["id", "name"]


class CertifyingInstitutionSerializer(serializers.ModelSerializer):
    certificates = CertificateIdName(many=True)

    class Meta:
        model = CertifyingInstitution
        fields = "__all__"

    def create(self, vd):
        certificates = vd.pop("certificates", [])
        certifying_institution = CertifyingInstitution.objects.create(**vd)

        certificate_serializer = CertificateSerializer()

        for certificate_data in certificates:
            certificate_serializer.create(
                {
                    "certifying_institution": certifying_institution,
                    **certificate_data,
                }
            )

        return certifying_institution
