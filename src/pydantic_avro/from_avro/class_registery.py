class ClassRegistry:
    """Singleton class to store generated Pydantic classes."""

    _instance = None
    _classes: dict = {}

    def __new__(cls):
        """Singleton implementation."""
        if cls._instance is None:
            cls._instance = super(ClassRegistry, cls).__new__(cls)
            cls._instance._classes = {}
        return cls._instance

    def add_class(self, name: str, class_def: str):
        """Add a class to the registry."""
        pass

    @property
    def classes(self) -> dict:
        """Get all classes in the registry."""
        pass

    def has_class(self, name: str) -> bool:
        """Check if a class is in the registry."""
        pass

    def clear(self):
        """Clear all classes from the registry."""
        pass
