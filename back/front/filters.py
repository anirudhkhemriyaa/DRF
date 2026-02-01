import django_filters
from .models import Student


class StudentFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(field_name='name' , lookup_expr='iexact') #'icontaains' #RangeFilter

    class Meta:
        model = Student
        fields = ['name']