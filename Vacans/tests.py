from django.test import TestCase

# account/views.py




# # models.py

# class Category(models.Model):
#     name = models.CharField(max_length=100)


# class Task(models.Model):
#     title = models.CharField(max_length=100)
#     category = models.ForeignKey(
#         Category,
#         on_delete=models.CASCADE,
#         related_name="tasks",
#     )

#     class Meta:
#         managed = True
#         verbose_name = 'Моя задача'
#         verbose_name_plural = 'Задачи'
#         permissions = [
#             ("complate_task", "Can complate all tasks"),
#             ("custom_add_post", "Can add post"),
#         ]


# # serializer.py

# class Task_serializer(ModelSerializer):
#     class Meta:
#         model = Task
#         fields = ["id", "title", "category"]


# # views.py

# @api_view(["GET", "POST"])
# def task_list_create(request):
#     if request.method == "POST":
#         # {"title": "Выучить Django", "category": 1}
#         serializer = Task_serializer(data=request.data)

#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=201)

#         return Response(serializer.errors, status=400)

#     # GET: ?title=Dja&category=Учёба&page=2
#     tasks = Task.objects.order_by("id")

#     title = request.query_params.get("title")
#     if title:
#         tasks = tasks.filter(title__startswith=title)

#     category = request.query_params.get("category")
#     if category:
#         tasks = tasks.filter(category__name=category)

#     # Сначала поиск, потом деление по 3 задачи на страницу.
#     paginator = Paginator(tasks, 3)
#     page_number = request.query_params.get("page", 1)
#     page = paginator.get_page(page_number)
#     serializer = Task_serializer(page.object_list, many=True)

#     return Response({
#         "total_tasks": paginator.count,
#         "total_pages": paginator.num_pages,
#         "current_page": page.number,
#         "results": serializer.data,
#     })


# @api_view(["PATCH"])
# def task_update(request, pk):
#     task = Task.objects.filter(id=pk).first()

#     if not task:
#         return Response({"message": "Такой задачи нет"}, status=404)

#     # partial=True позволяет отправить только поле, которое меняем.
#     serializer = Task_serializer(task, data=request.data, partial=True)

#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)

#     return Response(serializer.errors, status=400)


# # aggregate — один итог по всем задачам.
# @api_view(["GET"])
# def task_count(request):
#     result = Task.objects.aggregate(total_tasks=Count("id"))
#     return Response(result)


# # annotate — отдельный итог для каждой категории.
# @api_view(["GET"])
# def category_count(request):
#     # "tasks" берётся из related_name="tasks".
#     categories = Category.objects.annotate(total_tasks=Count("tasks"))
#     return Response(list(categories.values("name", "total_tasks")))


# # permissions.py


# # Пример над функцией, доступной сотрудникам:
# # @api_view(["POST"])
# # @custom_staff_required

# # Пример над функцией, которой нужно право complate_task:
# # @api_view(["POST"])
# # @custom_permission_required("task.complate_task")