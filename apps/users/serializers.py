from rest_framework import serializers
from django.contrib.auth import get_user_model


User = get_user_model()


# ======================================================
# User Display Serializer
# ======================================================

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = [
            "id",
            "username",
            "email",
            "phone_number",
            "profile_image",
            "role",
            "is_verified",
            "date_joined",
        ]

        read_only_fields = [
            "id",
            "date_joined",
        ]



# ======================================================
# User Create / Update Serializer
# ======================================================

class UserCreateSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        required=False
    )


    class Meta:

        model = User

        fields = [
            "username",
            "email",
            "password",
            "phone_number",
            "profile_image",
            "role",
            "is_verified",
        ]



    def create(self, validated_data):

        password = validated_data.pop(
            "password",
            None
        )

        user = User.objects.create(
            **validated_data
        )


        if password:
            user.set_password(password)


        user.save()

        return user



    def update(self, instance, validated_data):

        password = validated_data.pop(
            "password",
            None
        )


        for attr, value in validated_data.items():

            setattr(
                instance,
                attr,
                value
            )


        if password:

            instance.set_password(
                password
            )


        instance.save()

        return instance