import Pyro4

name = input("What is your name? ").strip()
print(Pyro4.Proxy("PYRONAME:library").welcome(name))
