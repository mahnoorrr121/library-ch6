"""A book request is passed Branch 1 -> 2 -> 3 and back to 1."""
import sys
import Pyro4

@Pyro4.expose
class Branch:
    def __init__(self, name, next_name):
        self.name = name
        self.next_name = next_name

    def process(self, visited):
        if self.name in visited:
            return [f"request completed at branch {self.name}"]
        print(f"Branch {self.name} forwarding to branch {self.next_name}")
        visited.append(self.name)
        next_branch = Pyro4.Proxy(f"PYRONAME:library.branch.{self.next_name}")
        return [f"passed on from branch {self.name}"] + next_branch.process(visited)

if __name__ == "__main__":
    name = sys.argv[1]
    next_name = str(int(name) % 3 + 1)
    daemon = Pyro4.Daemon()
    Pyro4.locateNS().register(f"library.branch.{name}", daemon.register(Branch(name, next_name)))
    print(f"Branch {name} ready")
    daemon.requestLoop()
