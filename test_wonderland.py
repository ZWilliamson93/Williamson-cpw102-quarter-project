from Wonderland import create_connected_room
from adventurelib import Bag, Room

def test_create_connected_room():
    # ARRANGE
    Room.items = Bag()
    Room.enemy = None
    start_room = Room("Starting test room.")

    # ACT
    result = create_connected_room(start_room, "north")

    # ASSERT
    assert isinstance(result, Room)
    assert start_room.north == result
    assert result.south == start_room
