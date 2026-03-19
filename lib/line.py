class Line:
    """A Line."""

    def __init__(self, begin, end, colour, opacity=1.0):
        """Construct."""
        self.begin = begin
        self.end = end
        self.colour = list(colour) + [opacity]

    def draw(self, ctx):
        """Draw."""
        ctx.rgba(*self.colour)

        ctx.move_to(self.begin.x, self.begin.y)
        ctx.line_to(self.end.x, self.end.y)
        ctx.stroke()
