# Protected attribute: self._attr
# Private attribute: self.__attr        <- name mangling

## Protected attribute
class Example:
    def __init__(self):
        self._protected = "for internal use"

obj = Example()
print(obj._protected)   # ⚠️ works, but you *shouldn’t* by convention

                                        # --- #

## Private attribute
class Example:
    def __init__(self):
        self.__private = "hidden"

obj = Example()

print(obj.__private)   # ❌ AttributeError
print(obj._Example__private)  # ✅ works if you know the mangled  but you *shouldn’t* by convention