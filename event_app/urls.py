from django.urls import path
from event_app.views import create_event,create_category,edit_event,delete_event,events,chek_or_perticipations,past_events,participate_events,CreateEvent,CreateCategory,EditEvent,DeleteEvent,AllEvents
urlpatterns = [
    # path('create-event/',create_event,name='create-event'),
    path('create-event-CBSV/',CreateEvent.as_view(),name='create-event-by-using-CBsV'),
    path("create-category/",create_category, name="create-category"),
    path("create-category/",CreateCategory.as_view(), name="create-category-CBsV"),
    path('update-event/<int:id>/',edit_event,name='update-event'),
    path('update-event-CBsV/<int:id>/',EditEvent.as_view(),name='update-event-CBsV'),
    path('delete-event/<int:id>/',delete_event,name='delete-event'),
    path('delete-event-CBsV/<int:id>/',DeleteEvent.as_view(),name='delete-event-CBsV'),
    path('events/',events,name='events'),
    path('events-CBsV/',AllEvents.as_view(),name='events-CBsV'),
    path('past-events/',past_events,name='past-events'),
    path('participate-events/',participate_events,name='participate'),
    path('participant-event/<int:event_id>',chek_or_perticipations,name='participant-event'),

    
]
