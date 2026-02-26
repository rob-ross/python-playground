
from C_generation.c_generator import BaseType, IGNORE_SET, SignQualifier, SIGNED_SET, NO_UNSIGNED_SET, POINTER_ONLY_SET, \
    POINTER_QUALIFIERS, generate_type_name, NO_POINTER_SET


# generate the enum CType and repr function


def enum_elem_name(enum_prefix: str, ss_prefix:str, abbrev: str, suffix: str="") -> str:
    return f"{enum_prefix}{ss_prefix}{abbrev}{suffix}".upper()
    

"""

    EnumStr params1[] = {
        { CTYPE_BOOL, "bool" },
        {CARRAY_ERR_NULL_ARG, "null argument"},
        {CARRAY_ERR_OUT_OF_MEM, "out of memory"},
        {CARRAY_ERR_EMPTY, "empty array"},
        {CARRAY_ERR_INDEX_OUT_OF_RANGE, "index out of range"},
        {(unsigned char) (-1), "unknown error"},
        {42, "Don't panic!"},
        NULL_ENUM_STR
    };

"""
    
def gen_CType_repr_test_data():
    macro_eol = ""
    macro_start = "UCharStr test_data[] = {"
    macro_end = "};\n"
    line_prefix = "{ "
    line_suffix = " },"
    enum_prefix = "CTYPE_"
    indent = " " * 4
    case_value_width = 24
    IGNORE_SET = {BaseType.DEFAULT}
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
                enum_constant = enum_elem_name(enum_prefix, ss.prefix, base_type.abbrev)
                enum_comma = f"{line_prefix}{enum_constant}, "
                type_name = generate_type_name(base_type, ss, False, "")
                macro_line = f"{enum_comma:{case_value_width}}\"{type_name}\"{line_suffix}"
                print(f"{indent}{macro_line}{macro_eol}")
            
            if base_type in NO_POINTER_SET:
                continue
            
            for pointer_qual in POINTER_QUALIFIERS:
                suffix = "_cptr" if pointer_qual.startswith(" const") else "_ptr"
                enum_constant = enum_elem_name(enum_prefix, ss.prefix, base_type.abbrev, suffix)
                enum_comma = f"{line_prefix}{enum_constant},"
                type_name = generate_type_name(base_type, ss, True, pointer_qual)
                macro_line = f"{enum_comma:{case_value_width}}\"{type_name}\"{line_suffix}"
                print(f"{indent}{macro_line}{macro_eol}")
    
    
    macro_line = f"{"NULL_ENUM_STR"}"
    print(f"{indent}{macro_line}{macro_eol}")
    print(f"{macro_end}\n")

    
# noinspection SpellCheckingInspection
def gen_CType_repr():
    macro_eol = ""
    macro_start = "const char *ctype_repr_str( const CTypeEnum ctype ) {\n    switch( ctype) {"
    macro_end = "    }\n}"
    line_prefix = "case "
    enum_prefix = "CTYPE_"
    indent = " " * 8
    case_value_width = 26
    IGNORE_SET = {BaseType.DEFAULT}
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
                enum_constant = enum_elem_name(enum_prefix, ss.prefix, base_type.abbrev)
                enum_colon = f"{line_prefix}{enum_constant}:"
                type_name = generate_type_name(base_type, ss, False, "")            
                macro_line = f"{enum_colon:{case_value_width}}  return \"{type_name}\";"                
                print(f"{indent}{macro_line}{macro_eol}")
            
            if base_type in NO_POINTER_SET:
                continue
            
            for pointer_qual in POINTER_QUALIFIERS:
                suffix = "_cptr" if pointer_qual.startswith(" const") else "_ptr"
                enum_constant = enum_elem_name(enum_prefix, ss.prefix, base_type.abbrev, suffix)
                enum_colon = f"{line_prefix}{enum_constant}:"
                type_name = generate_type_name(base_type, ss, True, pointer_qual)
                macro_line = f"{enum_colon:{case_value_width}}  return \"{type_name}\";"
                print(f"{indent}{macro_line}{macro_eol}")
                    

    macro_line = f"{'default:':{case_value_width}}  return \"unknown type\";"
    print(f"{indent}{macro_line}{macro_eol}")    
    print(f"{macro_end}\n")
    


# noinspection SpellCheckingInspection
def gen_CType_enum(macro_name: str, func_prefix: str):
    macro_eol = ""
    macro_start = "typedef enum CTypeEnum: unsigned char {"
    macro_end = "} CTypeEnum;"
    enum_prefix = "CTYPE_"
    tab_spaces = " " * 4
    current_indent = tab_spaces

    case_value_width = 13
    IGNORE_SET = {BaseType.DEFAULT}
    print(f"{macro_start} {macro_eol}")
    enum_line_count: int = 0

    def print_line(line: str) -> None:
        nonlocal enum_line_count, current_indent
        print(f"{line:20}", end= " ")
        enum_line_count += 1
        current_indent = ""
        
        if enum_line_count >= 3:
            enum_line_count = 0
            current_indent = tab_spaces
            print()

    for base_type in BaseType:
        enum_line_count = 0
        if base_type in IGNORE_SET:
            continue
        for ss in SignQualifier:
            if ss == SignQualifier.SIGNED and base_type not in SIGNED_SET:
                continue
            if ss == SignQualifier.UNSIGNED and base_type in NO_UNSIGNED_SET:
                continue
            
            if base_type not in POINTER_ONLY_SET:
                value_comma = f"{enum_elem_name(enum_prefix, ss.prefix, base_type.abbrev)},"
                macro_line  = f"{value_comma:{case_value_width}}"
                
                print_line(f"{current_indent}{macro_line}{macro_eol}")
            if base_type in NO_POINTER_SET:
                continue
            
            for pointer_qual in POINTER_QUALIFIERS:
                suffix = "_cptr" if pointer_qual.startswith(" const") else "_ptr"                
                value_comma = f"{enum_elem_name(enum_prefix, ss.prefix, base_type.abbrev, suffix)},"
                macro_line = f"{value_comma:{case_value_width}}"
                print_line(f"{current_indent}{macro_line}{macro_eol}")

    
    print(f"\n{macro_end}\n")


def main() :
    # gen_CType_enum("foo", "bar")
    print()
    # gen_CType_repr()
    gen_CType_repr_test_data()
    
if __name__ == '__main__':
    main()    
    
    