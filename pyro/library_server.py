"""Remote object: clients call its method over the network."""
import Pyro4

@Pyro4.expose
class Library:
    def welcome(self, name):
        return f"Welcome to the library, {name}"

daemon = Pyro4.Daemon()
Pyro4.locateNS().register("library", daemon.register(Library))
print("Library server ready")
daemon.requestLoop()
