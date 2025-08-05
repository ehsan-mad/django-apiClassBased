from rest_framework import serializers
from .models import Item, SubCategory

class ItemSerializer(serializers.ModelSerializer):
    user_information = serializers.StringRelatedField(source='created_by', read_only=True)
    class Meta:
        model = Item
        fields = '__all__'
    def create(self, validated_data):
        # Automatically set created_by to the current user
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)



class SubCategorySerializer(serializers.ModelSerializer):

    #items = ItemSerializer(many=True, read_only=True)
    #items = serializers.StringRelatedField(many=True, read_only=True)
    #items = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    items = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='item-detail')

    class Meta:
        model = SubCategory
        fields = '__all__'
