# '*args' allows us to accept a variable number of positional arguments
# '**kwargs' allows us to accept variable named arguments
#   >>> You can change 'args'/'kwargs' to any name
def f(*args, **kwargs):
    print("Positional:", args)
    print("Named:", kwargs)
    if kwargs["galleons"]:
        print(kwargs["galleons"])


f(100, 50, 25, galleons=100, sickles=50, knuts=25)
