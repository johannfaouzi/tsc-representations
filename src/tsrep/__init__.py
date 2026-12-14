"""tsrep: a controlled study of input representations for time series classification."""

from .algorithms import ALGORITHMS, RepresentationPipeline, get_algorithm
from .representations import REPRESENTATIONS, get_representation

__version__ = "0.1.0"

__all__ = ["ALGORITHMS", "REPRESENTATIONS", "RepresentationPipeline", "get_algorithm",
           "get_representation", "__version__"]
