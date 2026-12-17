from .models import TicketHistory


def create_ticket_history(
    ticket,
    user,
    action,
    old_status=None,
    new_status=None
):

    TicketHistory.objects.create(
        ticket=ticket,
        user=user,
        action=action,
        old_status=old_status,
        new_status=new_status
    )