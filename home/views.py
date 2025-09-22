from django.shortcuts import render, redirect, get_object_or_404
from .models import Market, Orders, Products, Market_Visitors
from django.contrib.auth.models import User
from django.db.models import Sum, F, Count, Q
from .utilities import get_visitor_ip
from django.http import HttpResponse


def profile(request, owner):
    owner_object = get_object_or_404(User, username=owner.lower())
    allMarkets = Market.objects.filter(owner=owner_object)

    return render(request, "site/profile.html", {"owner": owner_object, "markets": allMarkets})


def market(request):
    if request.method == "POST":

        user_id = request.session.get("my_user_id")
        marketName = request.POST.get("marketname")
        marketType = request.POST.get("markettype")

        owner = get_object_or_404(User, id=user_id)

        if Market.objects.filter(
            owner=owner, name=marketName, type=marketType
        ).exists():
            return redirect("profile", owner=owner.username)
        else:
            newMarket = Market.objects.create(
                owner=owner, name=marketName, type=marketType
            )
            newMarket.save()
            # make the market data accesable
            request.session["my_market_id"] = newMarket.id
            return redirect("dashboard", marketName=marketName)


def dashboard(request, marketName):
    # market data

    market = get_object_or_404(Market, name=marketName)
    # orders:

    # done_orders = Orders.objects.filter(status__in=["paid", "shipped"])

    # revenue
    total_revenue = market.done_orders.aggregate(revenue=Sum(F("product__price")))
    # products
    top_products = market.products.annotate(
        sold_orders=Count(
            "product_orders",
            filter=Q(product_orders__status="shipped")
            | Q(product_orders__status="paid"),
        )
    ).order_by("-sold_orders")

    # visitors
    ip = get_visitor_ip(request)
    if not Market_Visitors.objects.filter(market=market, ip_visitor=ip).exists():
        Market_Visitors.objects.create(market=market, ip_visitor=ip).save()
    # visitors_count = market.Visitors.count() done by the market opject directly

    return render(
        request,
        "site/dashboard.html",
        {
            "market": market,
            "revenue": total_revenue,
            "top_3_products": top_products[0:3],
        },
    )


def add_product(request):
    if request.method == "POST":
        product_market_name = request.POST.get("product_market")
        market_object = Market.objects.get(name=product_market_name)
        product_name = request.POST.get("product_name")
        description = request.POST.get("product_description")
        price = request.POST.get("product_price")
        quantity = request.POST.get("product_quantity")
        if not Products.objects.filter(
            name=product_name, description=description
        ).exists():
            new_product = Products.objects.create(
                name=product_name,
                description=description,
                price=price,
                quantity=quantity,
                market=market_object,
            )
            new_product.save()
            return redirect("dashboard", marketName=new_product.market.name)
        return HttpResponse("This product is already existed")


def market_profile(request, marketName):
    market = get_object_or_404(Market, name=marketName)

    return render(request, "site/market_profile.html", {"market": market})


def orders_page(request, marketName):
    market = get_object_or_404(Market, name=marketName)
    status = request.GET.get("status", "all")
    filtered_orders = market.market_orders.all()
    if status != "all":
        filtered_orders = filtered_orders.filter(status=status)

    return render(
        request,
        "site/orders.html",
        {"market": market, "filtered_orders": filtered_orders},
    )

def products_page(request,marketName):
    market = get_object_or_404(Market,name=marketName)
    return render(request,'site/products.html',{'market':market})
# Create your views here.
