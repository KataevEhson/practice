from django.shortcuts import render
from rest_framework.response import Response
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view
from .models import *
from .serializer import *
from .permission import *





@api_view(['GET'])
@login_required
def vacans_show_api_vievs(request):
    vacans = Vacansy.objects.filter()
    solarazier = Vacansy_serializer(vacans, many=True)
    return Response(solarazier.data)




@api_view(['GET'])
@login_required
@custom_staff_required
def aplication_show_api_vievs(request):
    aplications = Aplication.objects.filter()
    solarazier = Aplication_serializer(aplications, many=True)
    return Response(solarazier.data)


@api_view(['POST'])
@login_required
@custom_staff_required
def category_crate_api_vievs(request):
    name = request.data.get('name')

    if not name:
        return Response({"message":"Вы не велли title"})
    category = Category.objects.create(name = name)
    return Response({"message":"Категория успешно создана"})





@api_view(['POST'])
@login_required
@custom_staff_required
def vacansy_crate_api_vievs(request):
    category = request.data.get('category')
    salary = request.data.get('salary')
    title = request.data.get('title')
    description = request.data.get('description')
    company_name = request.data.get('company_name')

    if not category or not salary or not title or not description or not company_name:
        return Response({"message":"Пожалуйста проверте ваш запрос вы чтото не ввели или ввели но неправелно"})
    
    vacansy = Vacansy.objects.create(category_id = category, salary = salary, title = title, description = description, company_name = company_name)
    return Response({"message":"Вакансия успешно создана"})








@api_view(['POST'])
@login_required
@custom_staff_required
def aplication_crate_api_vievs(request):
    vacansy = request.data.get('vacansy')
    description = request.data.get('description')


    if not vacansy  or not description:
        return Response({"message":"Пожалуйста проверте ваш запрос вы чтото не ввели или ввели но неправелно"})
    
    aplication = Aplication.objects.create(user = request.user, vacansy_id = vacansy, description = description)
    return Response({"message":"Заявка успешно создана ждите когда его примут"})









@api_view(['PUT'])
@login_required
@custom_staff_required
def aplication_accept_api_views(request, pk):
    apliction = Aplication.objects.filter(id=pk).first()

    if apliction is None:
        return Response({"message": "Такой заявки нету"})

    apliction.status = True
    apliction.save()
    return Response({"message":"Заявка успешно принята"})









@api_view(['PUT'])
@login_required
@custom_staff_required
def vacansy_update_api_vievs(request, pk):
    category = request.data.get('category')

    salary = request.data.get('salary')

    title = request.data.get('title')

    description = request.data.get('description')

    company_name = request.data.get('company_name')

    vocansy = Vacansy.objects.filter(id = pk).first()

    if not category or not salary or not title or not description or not company_name:
        return Response({"message":"Пожалуйста проверте ваш запрос вы чтото не ввели или ввели но неправелно"})

    vocansy.category_id = category

    vocansy.salary = salary

    vocansy.title = title

    vocansy.description = description

    vocansy.company_name = company_name
    vocansy.save()
    
    return Response({"message":"Вакансия успешно обновлена"})







@api_view(['DELETE'])
@login_required
@custom_staff_required
def vacansy_delete_api_vievs(request, pk):

    vocansy = Vacansy.objects.filter(id = pk).first()



    if not vocansy:
        return Response({"message":"Такой вакансии нету"})


    vocansy.delete()
    vocansy.save()
    return Response({"message":"Успешно"})





@api_view(['DELETE'])
@login_required
@custom_staff_required
def aplication_delete_api_vievs(request, pk):

    aplication = Aplication.objects.filter(id = pk).first()



    if not aplication:
        return Response({"message":"Такой заявки нету"})

    aplication.delete()
    aplication.save()
    return Response({"message":"Успешно"})












@api_view(['PUT'])
@login_required
@custom_staff_required
def category_update_api_vievs(request, pk):
    name = request.data.get('name')

    catogory = Category.objects.filter(id = pk).first()

    if not name:
        return Response({"message":"Пожалуйста проверте ваш запрос вы чтото не ввели или ввели но неправелно"})


    catogory.name = name
    catogory.save()
    
    return Response({"message":"Категория успешно обновлена"})





@api_view(['DELETE'])
@login_required
@custom_staff_required
def category_delete_api_vievs(request, pk):

    category = Category.objects.filter(id = pk).first()



    if not category:
        return Response({"message":"Такой категории нету"})

    category.delete()
    category.save()
    return Response({"message":"Успешно"})




