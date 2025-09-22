from .models import Market
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from .utilities import avatar
def base_context(request):
    market = None
    avatar_letters = None
    owner = None
    
    
    ownerName = request.resolver_match.kwargs.get('owner') if request.resolver_match else None
    marketName = request.resolver_match.kwargs.get("marketName") if request.resolver_match else None
    if marketName:
        market = get_object_or_404(Market, name=marketName)
    if ownerName:
        owner = get_object_or_404(User,username=ownerName)
    if market or owner:
            
        try:
            avatar_letters = {
                "market_letters": avatar(market.name) if market else  None,
                
                "user_letters": avatar(owner.username) if owner else avatar(market.owner.username) ,
            }
        
        except Market.DoesNotExist:
            pass

    return {
        "market": market,
        "avatar": avatar_letters,
    }
