# core/fusion.py
# Operator fusion graph transforms (Week 3)


class FusionPass:
    """Applies graph-level operator fusion to reduce kernel launch overhead."""

    def fuse(self, graph):
        raise NotImplementedError
