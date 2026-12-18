from decimal import Decimal
from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Book, Category, Order, OrderItem

def home(request):
    books = Book.objects.select_related("category").all()
    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "")
    if query:
        books = books.filter(title__icontains=query) | books.filter(author__icontains=query)
    if category_id.isdigit():
        books = books.filter(category_id=int(category_id))
    return render(request, "store/home.html", {
        "books": books, "categories": Category.objects.all(),
        "selected_category": category_id, "query": query,
    })

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "store/book_detail.html", {"book": book})

def _cart_items(request):
    cart = request.session.get("cart", {})
    items, total = [], Decimal("0")
    for book_id, quantity in cart.items():
        book = Book.objects.filter(pk=book_id).first()
        if book:
            subtotal = book.price * quantity
            items.append({"book": book, "quantity": quantity, "subtotal": subtotal})
            total += subtotal
    return items, total

@require_POST
def cart_add(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    cart = request.session.get("cart", {})
    key = str(book.id)
    if int(cart.get(key, 0)) < book.stock:
        cart[key] = int(cart.get(key, 0)) + 1
        request.session["cart"] = cart
        messages.success(request, "Kitob savatchaga qo'shildi.")
    else:
        messages.warning(request, "Omborda bu kitobdan yetarli emas.")
    return redirect(request.META.get("HTTP_REFERER", "store:home"))

def cart_detail(request):
    items, total = _cart_items(request)
    return render(request, "store/cart.html", {"items": items, "total": total})

@require_POST
def cart_update(request, book_id):
    cart = request.session.get("cart", {})
    quantity = request.POST.get("quantity", "1")
    book = get_object_or_404(Book, pk=book_id)
    try:
        quantity = max(1, min(int(quantity), book.stock))
    except ValueError:
        quantity = 1
    cart[str(book_id)] = quantity
    request.session["cart"] = cart
    return redirect("store:cart")

@require_POST
def cart_remove(request, book_id):
    cart = request.session.get("cart", {})
    cart.pop(str(book_id), None)
    request.session["cart"] = cart
    return redirect("store:cart")

def checkout(request):
    items, total = _cart_items(request)
    if not items:
        messages.info(request, "Savatchangiz hozircha bo'sh.")
        return redirect("store:home")
    if request.method == "POST":
        name = request.POST.get("customer_name", "").strip()
        phone = request.POST.get("phone", "").strip()
        address = request.POST.get("address", "").strip()
        note = request.POST.get("note", "").strip()
        if not name or not phone or not address:
            messages.error(request, "Ism, telefon va manzilni to'ldiring.")
        else:
            with transaction.atomic():
                order = Order.objects.create(customer_name=name, phone=phone,
                    address=address, note=note, total=total)
                for item in items:
                    book = Book.objects.select_for_update().get(pk=item["book"].pk)
                    qty = item["quantity"]
                    if book.stock < qty:
                        messages.error(request, f"{book.title} omborda yetarli emas.")
                        order.delete()
                        return redirect("store:cart")
                    OrderItem.objects.create(order=order, book=book,
                                             quantity=qty, price=book.price)
                    book.stock -= qty
                    book.save(update_fields=["stock"])
            request.session["cart"] = {}
            return redirect("store:order_success", order_id=order.id)
    return render(request, "store/checkout.html", {"items": items, "total": total})

def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, "store/order_success.html", {"order": order})
