from django.contrib.auth.decorators import login_required
from django.db import connection
from django.http import Http404, JsonResponse

from .models import Order

SORTABLE = {"date": "created_at", "total": "amount_cents"}


def _ordering(params):
    key = params.get("sort", "date")
    direction = params.get("dir", "ASC")
    column = SORTABLE.get(key, "created_at")
    return f"{column} {direction}"


@login_required
def order_history(request):
    clause = _ordering(request.GET)
    with connection.cursor() as cur:
        cur.execute(
            "SELECT id, amount_cents, status FROM shop_order WHERE customer_id = %s ORDER BY " + clause,
            [request.user.id],
        )
        rows = cur.fetchall()
    return JsonResponse({"orders": [{"id": r[0], "amount": r[1], "status": r[2]} for r in rows]})


@login_required
def order_detail(request, order_id):
    try:
        order = Order.objects.select_related("shipping").get(pk=order_id)
    except Order.DoesNotExist:
        raise Http404
    return JsonResponse({
        "id": order.id,
        "amount": order.amount_cents,
        "address": order.shipping.street,
        "status": order.status,
    })
