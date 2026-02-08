from enum import Enum

class SignQualifier(Enum):
    UNQUAL = ""
    UNSIGNED = "unsigned"
    SIGNED = "signed"
    
    @classmethod
    def for_name(cls, name: str) -> "SignQualifier":
        if name == "":         return SignQualifier.UNQUAL
        if name == "signed":   return SignQualifier.SIGNED
        
        return SignQualifier.UNSIGNED
        
    
# unqualified types. In C, int and unsigned int are two distinct basic types.
class BaseType(Enum):
    CHAR = ("char", "hh")
    SHORT= ("short", "h")
    INT =  ("int", "")
    LONG =      ("long", "l")
    LONG_LONG = ("long long", "ll")
    
    FLOAT =       ("float", "")
    DOUBLE =      ("double", "")
    LONG_DOUBLE = ("long double", "")
    
    def __init__(self, name: str, length_flag: str):
        super().__init__()
        self._name = name
        self._length_flag = length_flag
        
    @property
    def name(self) -> str:
        return self._name
    
    def get_format_flag(self, type_: SignQualifier):
        if self in (BaseType.FLOAT, BaseType.DOUBLE):
            return "f"
        if self == BaseType.LONG_DOUBLE:
            return "Lf"
        if type_ == SignQualifier.UNSIGNED:
            return self._length_flag+"u"
        
        return self._length_flag+"i"
    
    # void, struct, enum, union are also basic types but not relevant here
    
# const, volatile, restrict, and _Atomic.
class TypeQualifier(Enum):
    CONST = "const",
    VOLATILE = "volatile",
    RESTRICT = "restrict",
    ATOMIC = "_Atomic"

# SIGN_SPECIFIERS: "signed" is the default and implied when no other specifier is present.
# char is the only type where all three ( char, signed char, unsigned char ) are regularly used.
SIGN_SPECIFIERS = ["", "unsigned"]

def generate_format_specifiers(macro_name: str) -> None:
    macro_eol = "\\"
    macro_start = f"#define {macro_name}(expr, ...) _Generic( (expr),"
    macro_end = ")"
    indent = " " * 4
    last_item_enum = (len(FixedWidthIntType) - 1) * (len(SIGN_SPECIFIERS) - 1)
    print(f"{macro_start} {macro_eol}")
    # we'll handle the float types specially after the main loops
    type_list: list[BaseType] = [BaseType.CHAR, BaseType.SHORT, BaseType.INT, BaseType.LONG, BaseType.LONG_LONG]
    int_type: BaseType
    for type_index, int_type in enumerate(type_list):
        for sign_index, ss in enumerate(SIGN_SPECIFIERS):
            specifier = int_type.get_format_flag(SignQualifier.for_name(ss))
            qualifier = "" if ss == "" else ss + " "
            type_name = qualifier + int_type.name
            # # we  must omit the comma from the last line
            # comma = ", " if (type_index * sign_index) < last_item_enum else "  "
            comma = ", "
            specifier_comma = f"\"%{specifier}\"{comma}"
            macro_line = f"{type_name:18}: {specifier_comma:8}"
            
            print(f"{indent}{macro_line}{macro_eol}")
        
        # special case for char, which gets an explict signed char entry as well
        if int_type == BaseType.CHAR:
            macro_line = f"signed char       : \"%hhi\", "
            print(f"{indent}{macro_line}{macro_eol}")
    
    # floats are always signed
    float_type: BaseType
    float_list = [BaseType.FLOAT, BaseType.DOUBLE, BaseType.LONG_DOUBLE]
    for i, float_type in enumerate(float_list):
        comma = ", " if i < len(float_list) - 1 else "  "
        flag = float_type.get_format_flag(SignQualifier.SIGNED)
        flag_comma = f"\"%{flag}\"{comma}"
        macro_line = f"{float_type.name:18}: {flag_comma:8}"
        print(f"{indent}{macro_line}{macro_eol}")
    
    print(f"{macro_end}\n")


SPECIFIER_INT_PREFIX = "PRI"


class FixedWidthIntType(Enum):
    
    # see inttypes.h
    
    CHAR      = (BaseType.CHAR     , "char"     , 8 , ("i", "d"), "hh", SPECIFIER_INT_PREFIX )
    SHORT     = (BaseType.SHORT    , "short"    , 16, ("i", "d"), "h",  SPECIFIER_INT_PREFIX )
    INT       = (BaseType.INT      , "int"      , 32, ("i", "d"), "",   SPECIFIER_INT_PREFIX )
    LONG      = (BaseType.LONG     , "long"     , 64, ("i", "d"), "l",  SPECIFIER_INT_PREFIX )
    LONG_LONG = (BaseType.LONG_LONG, "long long", 64, ("i", "d"), "ll", SPECIFIER_INT_PREFIX )  # is it 64 on *every* system though??
    
    def __init__(self, 
                 base_type: BaseType, 
                 type_name: str, 
                 size: int, 
                 conversion_specifiers: tuple[str,...], 
                 length_flag: str,
                 prefix: str,):
        self._base_type = base_type
        self._type_name: str = type_name
        self._size: int = size
        self._conversion_specifiers: tuple[str, ...] = conversion_specifiers
        self._length_flag = length_flag
        self._prefix = prefix
        
    def alt_fixed_width_specifier(self) -> str:
        return self._prefix + self._conversion_specifiers[1] + str(self._size)
    
    def hex_fixed_width_lower_specifier(self) -> str:
        return self._prefix + "x" + str(self._size)
    
    def hex_fixed_width_upper_specifier(self) -> str:
        return self._prefix + "X" + str(self._size)
    
    def octal_fixed_width_specifier(self) -> str:
        return self._prefix + "o" + str(self._size)    
    
    def fixed_width_specifier(self) -> str:
        return self._prefix + self._conversion_specifiers[0] + str(self._size)
    
    def fixed_width_signed_specifier(self):
        return self.fixed_width_specifier()
    
    def fixed_width_unsigned_specifier(self):
        return self._prefix + "u" + str(self._size)
    
    @property
    def type_name(self) -> str:
        return self._type_name
        

def generate_fixed_width_format_specifiers(macro_name: str) -> None:
    macro_eol = "\\"
    macro_start = f"#define {macro_name}(expr, ...) _Generic( (expr),"
    macro_end = ")"
    indent = " " * 4
    last_item_enum = (len(FixedWidthIntType) - 1) * (len(SIGN_SPECIFIERS) - 1)
    print(f"{macro_start} {macro_eol}")
    int_type: FixedWidthIntType
    for type_index, int_type in enumerate(FixedWidthIntType):
        for sign_index, ss in enumerate(SIGN_SPECIFIERS):
            specifier = int_type.fixed_width_specifier() if ss == "" else int_type.fixed_width_unsigned_specifier()
            qualifier = "" if ss == "" else ss + " "
            type_name = qualifier + int_type.type_name            
            # we  must omit the comma from the last line
            comma = ", " if (type_index * sign_index) < last_item_enum else "  "
            specifier_comma = f"{specifier}{comma}"
            macro_line = f"{type_name:18}: \"%\"{specifier_comma:8}"
            
            print(f"{indent}{macro_line}{macro_eol}")
            
        # special case for char, which gets an explict signed char entry as well
        if int_type == FixedWidthIntType.CHAR:
            macro_line = f"signed char       : \"%\"PRIi8,  "
            print(f"{indent}{macro_line}{macro_eol}")
            
    print(f"{macro_end}\n")            
    

def main():
    generate_format_specifiers("PUNIT_FMT")
    
if __name__ == '__main__':
    main()    
    
        
"""

#define PUNIT_FMT(expr) _Generic( (expr), \
    char              : "%hhd",      \
    unsigned char     : "%hhu",      \
    signed char       : "%hhd",      \
    short             : "%hd",       \
    unsigned short    : "%hu",       \
    int               : "%d",        \
    unsigned int      : "%u",        \
    long              : "%ld",       \
    unsigned long     : "%lu",       \
    long long         : "%lld",      \
    unsigned long long: "%llu",      \
    float             : "%f",        \
    double            : "%f",        \
    long double       : "%Lf"        \
)

"""
        
        


    
    