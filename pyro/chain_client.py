import Pyro4

for step in Pyro4.Proxy("PYRONAME:library.branch.1").process([]):
    print(step)
