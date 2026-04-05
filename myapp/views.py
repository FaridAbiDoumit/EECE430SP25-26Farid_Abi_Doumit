import logging
from django.contrib import messages
from django.db import DatabaseError, IntegrityError
from django.shortcuts import render, redirect, get_object_or_404
from .models import Player
from .forms import PlayerForm

logger = logging.getLogger(__name__)
#this function is for showing players in the database, it gets all the players and sends them to the player list template
def player_list(request):
    players = Player.objects.all()
    return render(request, 'myapp/player_list.html', {'players': players})

#this function is for creating a new player
def createplayer(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Player added successfully.')
                return redirect('player_list')
            #here the potential errors tht could happen are handled
            except IntegrityError:
                messages.error(request, 'Could not save the player because of a data issue.')
            #if we aren't able to connect to the database or there is some other database error, we show the below message
            except DatabaseError:
                logger.exception('Database error while creating player')
                messages.error(request, 'Could not save the player due to a database error. Please try again.')
            #if an error occured and we don't know what its type is, we refer to it as unexpected error
            except Exception:
                logger.exception('Unexpected error while creating player')
                messages.error(request, 'An unexpected error occurred while saving the player.')
    else:
        form = PlayerForm()

    return render(request, 'myapp/player_form.html', {'form': form, 'title': 'Add New Player'})

# the function for updating a player, it is similar to the create function but with some differences,
# such as the instance parameter in the form and the title of the page
def updateplayer(request, pk):
    player = get_object_or_404(Player, pk=pk)

    if request.method == 'POST':
        form = PlayerForm(request.POST, instance=player)
        if form.is_valid():
            try:
                form.save()
                #if successful, user gets a success message and is redirected to the player list page
                messages.success(request, 'Player updated successfully.') 
                return redirect('player_list')
            #the potential errors tht could happen are handled here
            except IntegrityError:
                messages.error(request, 'Data error happened while updating the player. Plase try again')
            except DatabaseError:
                logger.exception('Database error while updating player %s', pk)
                messages.error(request, 'Database error occurred while updating the player. Please try again')
            except Exception:
                logger.exception('Unexpected error while updating player %s', pk)
                messages.error(request, 'An unexpected error occurred while updating the player. Please try again')
    else:
        form = PlayerForm(instance=player)

    return render(request, 'myapp/player_form.html', {'form': form, 'title': 'Update Player'})

#now the function for deleting a player
def deleteplayer(request, pk):
    player = get_object_or_404(Player, pk=pk)

    if request.method == 'POST':
        try:
            player.delete()
            #also shows a success message if the delete is successful
            messages.success(request, 'Player deleted successfully.')
            return redirect('player_list')
        #raises the different errors that must be raised
        except DatabaseError:
            logger.exception('Database error while deleting player %s', pk)
            messages.error(request, 'Could not delete the player due to a database error. Please try again.')
            return redirect('player_list')
        except Exception:
            logger.exception('Unexpected error while deleting player %s', pk)
            messages.error(request, 'An unexpected error occurred while deleting the player.')
            return redirect('player_list')

    return render(request, 'myapp/player_confirm_delete.html', {'player': player})


def custom_404(request, exception):
    return render(request, '404.html', status=404)


def custom_500(request):
    return render(request, '500.html', status=500)