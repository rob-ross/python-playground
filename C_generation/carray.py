from C_generation.c_generator import BaseType, IGNORE_SET, SignQualifier, SIGNED_SET, NO_UNSIGNED_SET, POINTER_ONLY_SET, \
    generate_type_name, NO_POINTER_SET, POINTER_QUALIFIERS

"""
    #define CARRAY_ELEM_TYPES(X)        \
        X(bool,                      _bool)        \
        X(bool*,                     _bool_ptr)    \
        X(bool const*,               _bool_cptr)   \
        ...
"""

def gen_carray_elem_types():
    macro_eol = "   \\"
    macro_start = f"#define CARRAY_ELEM_TYPES(X)"
    macro_end = ""
    indent = " " * 4
    TYPE_NAME_WIDTH = 30
    case_value_width = 26
    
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
                type_name_comma = f"X({type_name},"
                suffix = f"_{ss.prefix}{base_type.abbrev} )"
                macro_line = f"{type_name_comma:{TYPE_NAME_WIDTH}}{suffix:{case_value_width}}"
                
                print(f"{indent}{macro_line}{macro_eol}")
            
            if base_type in NO_POINTER_SET:
                continue
            
            for pointer_qual in POINTER_QUALIFIERS:
                type_name = generate_type_name(base_type, ss, True, pointer_qual)
                type_name_comma = f"X({type_name},"
                ending = ("_cptr" if pointer_qual.startswith(" const") else "_ptr")
                suffix = f"_{ss.prefix}{base_type.abbrev}{ending} )"
                macro_line = f"{type_name_comma:{TYPE_NAME_WIDTH}}{suffix:{case_value_width}}"
                print(f"{indent}{macro_line}{macro_eol}")


    
# noinspection SpellCheckingInspection
def gen_repr_macro(macro_name: str, func_prefix: str):
    macro_eol = "   \\"
    macro_start = f"#define {macro_name}( N, A, M, L) _Generic((A)[0],"
    macro_end = ")(N, A, M, L)"
    indent = " " * 4
    TYPE_NAME_WIDTH = 26
    case_value_width = 26
    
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
                function_name = f"{func_prefix}_{macro_name}_{ss.prefix}{base_type.abbrev}"
                
                value_comma = f"{function_name},"
                macro_line = f"{type_name:{TYPE_NAME_WIDTH}}: {value_comma:{case_value_width}}"
                
                print(f"{indent}{macro_line}{macro_eol}")
            
            if base_type in NO_POINTER_SET:
                continue
            
            for pointer_qual in POINTER_QUALIFIERS:
                type_name = generate_type_name(base_type, ss, True, pointer_qual)
                suffix = "_cptr" if pointer_qual.startswith(" const") else "_ptr"
                function_name = f"{func_prefix}_{macro_name}_{ss.prefix}{base_type.abbrev}{suffix}"
                value_comma = f"{function_name},"
                macro_line = f"{type_name:{TYPE_NAME_WIDTH}}: {value_comma:{case_value_width}}"
                print(f"{indent}{macro_line}{macro_eol}")
    
    type_name = "default"
    value_comma = f"carray_repr_void_ptr"
    macro_line = f"{type_name:{TYPE_NAME_WIDTH}}: {value_comma:{case_value_width}}"
    print(f"{indent}{macro_line}{macro_eol}")        
    print(f"{macro_end}\n")


# noinspection SpellCheckingInspection
def gen_carray_types_h():
    include = '#include "carray_template.inc"'
    type_ = 'CARRAY_T'
    name  = 'CARRAY_NAME'
    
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
                
                print(f"#define {type_} {type_name}")
                print(f"#define {name} _{ss.prefix}{base_type.abbrev}")
                print(f"{include}")
                print(f"#undef {type_}")
                print(f"#undef {name}\n")
            
            if base_type in NO_POINTER_SET:
                continue
            
            for pointer_qual in POINTER_QUALIFIERS:
                type_name = generate_type_name(base_type, ss, True, pointer_qual)
                suffix = "_cptr" if pointer_qual.startswith(" const") else "_ptr"
                print(f"#define {type_} {type_name}")
                print(f"#define {name} _{ss.prefix}{base_type.abbrev}{suffix}")
                print(f"{include}")
                print(f"#undef {type_}")
                print(f"#undef {name}\n")
        
        


def main():
    # gen_carray_types_h()
    gen_repr_macro("repr", "carray")
    print()
    gen_carray_elem_types()

if __name__ == '__main__':
    main()