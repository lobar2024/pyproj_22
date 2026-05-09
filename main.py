from functools import reduce

def compose(*funcs):
    """f(g(h(x))) — o'ngdan chapga."""
    return reduce(lambda f, g: lambda x: f(g(x)), funcs)

def pipe(*funcs):
    """h(g(f(x))) — chapdan o'ngga."""
    return reduce(lambda f, g: lambda x: g(f(x)), funcs)

if __name__ == "__main__":
    double   = lambda x: x * 2
    add_ten  = lambda x: x + 10
    square   = lambda x: x ** 2

    f = compose(square, add_ten, double)
    print(f(3))   # square(add_ten(double(3))) = square(16) = 256

    p = pipe(double, add_ten, square)
    print(p(3))   # square(add_ten(double(3))) = 256

    # Matn pipeline
    clean = pipe(
        str.strip,
        str.lower,
        lambda s: s.replace(" ", "_")
    )
    print(clean("  Hello World  "))  # hello_world
