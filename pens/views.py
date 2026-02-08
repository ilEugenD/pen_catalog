from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Case, When, Value, IntegerField, Q
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Pen
from .forms import PenForm


def pen_list(request):
    pens = Pen.objects.all()

    # Получаем параметры фильтрации из GET-запроса
    search_query = request.GET.get('search', '').strip()
    color_filters = request.GET.getlist('color')
    type_filters = request.GET.getlist('type')
    brand_filters = request.GET.getlist('brand')

    # Применяем поиск (регистронезависимый)
    if search_query:
        # Очищаем запрос от лишних пробелов
        search_query = ' '.join(search_query.split())
        # Регистронезависимый поиск по всем полям
        pens = pens.filter(
            Q(name__icontains=search_query) |
            Q(brand__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Применяем фильтр по цвету (множественный выбор)
    if color_filters:
        # Убираем пустые значения
        color_filters = [c for c in color_filters if c]
        if color_filters:
            color_query = Q()
            for color in color_filters:
                color_query |= Q(color=color)
            pens = pens.filter(color_query)

    # Применяем фильтр по типу (множественный выбор)
    if type_filters:
        # Убираем пустые значения
        type_filters = [t for t in type_filters if t]
        if type_filters:
            type_query = Q()
            for pen_type in type_filters:
                type_query |= Q(pen_type=pen_type)
            pens = pens.filter(type_query)

    # Фильтр по нескольким брендам
    if brand_filters:
        # Убираем пустые значения
        brand_filters = [b for b in brand_filters if b]
        if brand_filters:
            brand_query = Q()
            for brand in brand_filters:
                brand_query |= Q(brand=brand)
            pens = pens.filter(brand_query)

    # Получаем параметры простой сортировки
    sort_by = request.GET.get('sort1', 'brand')
    order = request.GET.get('order1', 'asc')

    # Определяем порядок сортировки цветов
    color_order_mapping = {
        'blue': 1,
        'black': 2,
        'red': 3,
        'green': 4,
        'multicolor': 5,
    }

    # Добавляем аннотацию для сортировки по цвету
    pens = pens.annotate(
        color_order=Case(
            *[When(color=color, then=Value(order_value))
              for color, order_value in color_order_mapping.items()],
            default=Value(99),
            output_field=IntegerField(),
        )
    )

    # Применяем сортировку
    if sort_by == 'name':
        if order == 'desc':
            pens = pens.order_by('-name')
        else:
            pens = pens.order_by('name')
    elif sort_by == 'brand':
        if order == 'desc':
            pens = pens.order_by('-brand', '-name')
        else:
            pens = pens.order_by('brand', 'name')
    elif sort_by == 'color':
        if order == 'desc':
            pens = pens.order_by('-color_order')
        else:
            pens = pens.order_by('color_order')

    # Получаем список уникальных брендов для фильтра
    brands = Pen.objects.values_list('brand', flat=True).distinct().order_by('brand')

    context = {
        'pens': pens,
        'search_query': search_query,
        'color_filters': color_filters,
        'type_filters': type_filters,
        'brand_filters': brand_filters,
        'sort1': sort_by,
        'order1': order,
        'color_choices': Pen.COLOR_CHOICES,
        'type_choices': Pen.TYPE_CHOICES,
        'brands': brands,
    }

    return render(request, 'pens/pen_list.html', context)


def pen_detail(request, pk):
    pen = get_object_or_404(Pen, pk=pk)

    # Увеличиваем счетчик просмотров
    pen.increment_views()

    return render(request, 'pens/pen_detail.html', {'pen': pen})


def add_pen(request):
    if request.method == 'POST':
        form = PenForm(request.POST, request.FILES)
        if form.is_valid():
            pen = form.save()
            messages.success(request, f'Ручка "{pen.brand} {pen.name}" успешно добавлена в каталог!')
            return redirect('pen_detail', pk=pen.pk)
    else:
        form = PenForm()

    return render(request, 'pens/add_pen.html', {'form': form})


def edit_pen(request, pk):
    pen = get_object_or_404(Pen, pk=pk)

    if request.method == 'POST':
        form = PenForm(request.POST, request.FILES, instance=pen)
        if form.is_valid():
            pen = form.save()
            messages.success(request, f'Ручка "{pen.brand} {pen.name}" успешно обновлена!')
            return redirect('pen_detail', pk=pen.pk)
    else:
        form = PenForm(instance=pen)

    return render(request, 'pens/edit_pen.html', {'form': form, 'pen': pen})


def delete_pen(request, pk):
    pen = get_object_or_404(Pen, pk=pk)

    if request.method == 'POST':
        brand_name = pen.brand
        model_name = pen.name
        pen.delete()
        messages.success(request, f'Ручка "{brand_name} {model_name}" успешно удалена из каталога!')
        return redirect('pen_list')

    return render(request, 'pens/delete_pen.html', {'pen': pen})