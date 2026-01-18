from django.shortcuts import render

from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

from .models import Product,Category,Order

# Create your views here.


def paginate_data(request, page_num, data_list):
    items_per_page, max_pages = 1, 10
    paginator = Paginator(data_list, items_per_page)
    last_page_number = paginator.num_pages

    try:
        data_list = paginator.page(page_num)
    except PageNotAnInteger:
        data_list = paginator.page(1)
    except EmptyPage:
        data_list = paginator.page(paginator.num_pages)

    current_page = data_list.number
    start_page = max(current_page - int(max_pages / 2), 1)
    end_page = start_page + max_pages 
    

    if end_page > last_page_number:
        end_page = last_page_number + 1
        start_page = max(end_page - max_pages, 1)

    paginator_list = range(start_page, end_page)

    return data_list, paginator_list, last_page_number

def products(request):

    products_list = Product.objects.all().order_by('-created_at')
    
    #for Pagination
    page_number = request.GET.get('page', 1)
    products_list, paginator_list, last_page_number = paginate_data(request, page_number, products_list)
    
    
    context={
        'products_list': products_list,
        'paginator_list': paginator_list,
        'last_page_number': last_page_number
    }
    return render(request, 'products/list.html', context)
def categories(request):

    category_list = Category.objects.all().order_by('-created_at')
    
    #for Pagination
    page_number = request.GET.get('page', 1)
    category_list, paginator_list, last_page_number = paginate_data(request, page_number, category_list)
    
    
    context={
        'category_list': category_list,
        'paginator_list': paginator_list,
        'last_page_number': last_page_number
    }
    return render(request, 'categories/list.html', context)
def orders(request):

    order_list = Order.objects.all().order_by('-created_at')
    
    #for Pagination
    page_number = request.GET.get('page', 1)
    order_list, paginator_list, last_page_number = paginate_data(request, page_number, order_list)
    
    
    context={
        'order_list': order_list,
        'paginator_list': paginator_list,
        'last_page_number': last_page_number
    }
    return render(request, 'orders/list.html', context)