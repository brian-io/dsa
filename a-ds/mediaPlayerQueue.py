from random import randint
# from queues import Queue, Node
import time


class Node(object):
    def __init__(self, data=None, next=None, prev=None):
        self.data = None
        self.next = None
        self.prev = None


class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def enqueue(self, data):
        new_node = Node(data, None, None)
        if self.head is None:
            self.head = new_node
            self.tail = self.head
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.count += 1

    def dequeue(self):
        if self.count == 1:
            self.count -= 1
            self.head = None
            self.tail = None
        elif self.count > 1:
            self.head = self.head.next
            self.head.prev = None
            self.count -= 1

        return self.head

class Track:
    def __init__(self, title=None):
        self.title = title
        self.length = randint(5, 10)


class MediaPlayerQueue(Queue):
    def __init__(self):
        super(MediaPlayerQueue, self).__init__()

    def add_track(self, track):
        self.enqueue(track)

    def play(self):
        while self.count > 0:
            current_track_node = self.dequeue()
            print(current_track_node.data)

            print("Now playing {}".format(current_track_node.data.title))
            time.sleep(current_track_node.data.length)


track1 = Track("Session")
track2 = Track("Meteora")
track3 = Track("Oh black star")
track4 = Track("Watch that chicken")
track5 = Track("Don't go")


media_player = MediaPlayerQueue()
media_player.add_track(track1)
media_player.add_track(track2)
media_player.add_track(track3)
media_player.add_track(track4)
media_player.add_track(track5)

print(media_player)
media_player.play()
