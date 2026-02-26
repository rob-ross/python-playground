from enum import Enum

class SignQualifier(Enum):
    UNQUAL   = ("", "")
    UNSIGNED = ("unsigned", "u")
    SIGNED   = ("signed", "s")
    
    @classmethod
    def for_name(cls, name: str) -> "SignQualifier":
        if name == "":         return SignQualifier.UNQUAL
        if name == "signed":   return SignQualifier.SIGNED
        
        return SignQualifier.UNSIGNED

    def __init__(self, name, prefix):
        self._name = name
        self._prefix = prefix
        
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def prefix(self) ->str:
        return self._prefix


    
# unqualified types. In C, int and unsigned int are two distinct basic types.
class BaseType(Enum):
    BOOL = ("bool", "")
    CHAR = ("char", "hh")
    SHORT= ("short", "h")
    INT =  ("int", "")
    LONG =      ("long", "l")
    LONG_LONG = ("long long", "ll", "llong")
    
    FLOAT =       ("float", "f")
    DOUBLE =      ("double", "f")
    LONG_DOUBLE = ("long double", "Lf", "ldouble")
    
    COMPLEX_FLOAT       = ("float _Complex", "f", "fcomplex")
    COMPLEX_DOUBLE      = ("double _Complex", "f", "dcomplex")
    COMPLEX_LONG_DOUBLE = ("long double _Complex", "LF", "ldcomplex")
    
    VOID        = ("void", "")

    DEFAULT     = ("default", "")

        
    def __init__(self, name: str, length_flag: str, abbreviation=""):
        super().__init__()
        self._name = name
        self._length_flag = length_flag
        self._abbreviation = abbreviation
        
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def abbrev(self) ->str:
        if not self._abbreviation:
            return self._name
        return self._abbreviation
    
    def get_format_flag(self, type_: SignQualifier):
        if self in (BaseType.FLOAT, BaseType.DOUBLE, BaseType.LONG_DOUBLE, BaseType.VOID, BaseType.DEFAULT):
            return self._length_flag
        if type_ == SignQualifier.UNSIGNED:
            return self._length_flag+"u"
        
        return self._length_flag+"d"
    
    # void, struct, enum, union are also basic types but not relevant here
    
# const, volatile, restrict, and _Atomic.
class TypeQualifier(Enum):
    CONST = "const",
    VOLATILE = "volatile",
    RESTRICT = "restrict",
    ATOMIC = "_Atomic"

def conversion_specifier(base_type: BaseType, sign: SignQualifier, is_pointer:bool, pointer_qualifier: str):
    if base_type == BaseType.DEFAULT:
        return "%p"
    return "%" + base_type.get_format_flag(sign) if not is_pointer else "%p"

def case_value_typename(base_type: BaseType, sign_qualifier: SignQualifier, is_pointer:bool, pointer_qualifier:str):
    if base_type == BaseType.DEFAULT:
        return "unknown"
    return generate_type_name(base_type, sign_qualifier, is_pointer, pointer_qualifier)

def generate_type_name(base_type: BaseType, sign_qualifier: SignQualifier, is_pointer:bool, pointer_qualifier:str):
    sign_specifier = str(sign_qualifier.name)
    if sign_specifier:
        sign_specifier += " "
    return f"{sign_specifier}{base_type.name}{pointer_qualifier}"
    

# char is the only type where all three ( char, signed char, unsigned char ) are regularly used.
SIGNED_SET = {BaseType.CHAR}
NO_UNSIGNED_SET = {
    BaseType.FLOAT, BaseType.DOUBLE, BaseType.LONG_DOUBLE, 
    BaseType.COMPLEX_FLOAT, BaseType.COMPLEX_DOUBLE, BaseType.COMPLEX_LONG_DOUBLE, 
    BaseType.VOID, BaseType.BOOL, BaseType.DEFAULT
}
POINTER_ONLY_SET = {BaseType.VOID}
NO_POINTER_SET = {BaseType.DEFAULT}
IGNORE_SET = {BaseType.DEFAULT, BaseType.COMPLEX_FLOAT, BaseType.COMPLEX_DOUBLE, BaseType.COMPLEX_LONG_DOUBLE}
# SIGN_SPECIFIERS: "signed" is the default and implied when no other specifier is present.
SIGN_SPECIFIERS = ["", "unsigned"]
POINTER_QUALIFIERS = ["*", " const*"]

def generate_format_specifiers2(macro_name: str, value_func, case_value_width: int) -> None:
    macro_eol = "   \\"
    macro_start = f"#define {macro_name}(expr, ...) _Generic( (expr),"
    macro_end = ")"
    indent = " " * 4
    TYPE_NAME_WIDTH = 26
    
    print(f"{macro_start} {macro_eol}")
    
    for base_type in BaseType:
        if base_type in IGNORE_SET:
            continue
        for ss in SignQualifier:
            if ss == SignQualifier.SIGNED and base_type not in SIGNED_SET:
                continue
            if ss == SignQualifier.UNSIGNED and base_type in NO_UNSIGNED_SET:
                continue
            
            if base_type not in POINTER_ONLY_SET:
                type_name = generate_type_name(base_type, ss, False, "")
                case_value =  value_func(base_type, ss, False, "")
                value_comma = f"\"{case_value}\","
                macro_line = f"{type_name:{TYPE_NAME_WIDTH}}: {value_comma:{case_value_width}}"
            
                print(f"{indent}{macro_line}{macro_eol}")       
        
            if base_type in NO_POINTER_SET:
                continue
                
            for pointer_qual in POINTER_QUALIFIERS:
                type_name = generate_type_name(base_type, ss, True, pointer_qual)
                case_value =  value_func(base_type, ss, True, pointer_qual)
                value_comma = f"\"{case_value}\","
                macro_line = f"{type_name:{TYPE_NAME_WIDTH}}: {value_comma:{case_value_width}}"
                print(f"{indent}{macro_line}{macro_eol}")
                
                
                
    type_name = "default"
    case_value =  value_func(BaseType.DEFAULT, SignQualifier.UNQUAL, False, "")
    value_comma = f"\"{case_value}\""
    macro_line = f"{type_name:{TYPE_NAME_WIDTH}}: {value_comma:{case_value_width}}"
    print(f"{indent}{macro_line}{macro_eol}")
    print(f"{macro_end}\n") 


def generate_PV_macro_tests():
    type_var_width = 55
    
    for base_type in BaseType:
        if base_type in IGNORE_SET:
            continue
        for ss in SignQualifier:
            if ss == SignQualifier.SIGNED and base_type not in SIGNED_SET:
                continue
            if ss == SignQualifier.UNSIGNED and base_type in NO_UNSIGNED_SET:
                continue
            
            scalar_var_name: str = ""
            if base_type not in POINTER_ONLY_SET:
                # declare a variable of the type and initialize it with a value. 
                type_name = generate_type_name(base_type, ss, False, "")
                scalar_var_name = type_name.replace(" ", "_") + "_v"
                type_var = f"{type_name} {scalar_var_name}"
                print(f"{type_var:{type_var_width}} = 42;")
                print(f"PVL({scalar_var_name});")
            
            if base_type in NO_POINTER_SET:
                continue
            
            for pointer_qual in POINTER_QUALIFIERS:
                type_name = generate_type_name(base_type, ss, True, pointer_qual)
                pointer_var_name = type_name.replace(" ", "_").replace("*", "") + "_ptr"
                if not scalar_var_name:
                    scalar_var_name = '"foo"'
                type_var = f"{type_name} {pointer_var_name}"
                print(f"{type_var:{type_var_width}} = &{scalar_var_name};")
                print(f"PVL({pointer_var_name});")
    
    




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
     generate_format_specifiers2("CONVERSION_FMT", conversion_specifier, 20)
    # print()
    # generate_format_specifiers2("TYPE_STR", case_value_typename, 28)
    # generate_PV_macro_tests()
    
if __name__ == '__main__':
    main()    
        
        


    
    