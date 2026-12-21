# Docstring parsers

## **Main API**

## parse

```
parse(
    docstring: Docstring,
    parser: DocstringStyle | Parser | None,
    **options: Any,
) -> list[DocstringSection]
```

Parse the docstring.

Parameters:

- ### **`docstring`**

  (`Docstring`) –

  The docstring to parse.
- ### **`parser`**

  (`DocstringStyle | Parser | None`) –

  The docstring parser to use. If None, return a single text section.
- ### **`**options`**

  (`Any`, default: `{}` ) –

  The options accepted by the parser.

Returns:

- `list[DocstringSection]` –

  A list of docstring sections.

## parse\_auto

```
parse_auto(
    docstring: Docstring,
    *,
    method: DocstringDetectionMethod = "heuristics",
    style_order: list[Parser]
    | list[DocstringStyle]
    | None = None,
    default: Parser | DocstringStyle | None = None,
    per_style_options: PerStyleOptions | None = None,
) -> list[DocstringSection]
```

Parse a docstring by automatically detecting the style it uses.

See [`infer_docstring_style`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/parsers/index.md#griffe.infer_docstring_style> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">infer_docstring_style</span>") for more information on the available parameters.

Parameters:

- ### **`docstring`**

  (`Docstring`) –

  The docstring to parse.
- ### **`method`**

  (`DocstringDetectionMethod`, default: `'heuristics'` ) –

  The method to use to infer the parser.
- ### **`style_order`**

  (`list[Parser] | list[DocstringStyle] | None`, default: `None` ) –

  The order of the styles to try when inferring the parser.
- ### **`default`**

  (`Parser | DocstringStyle | None`, default: `None` ) –

  The default parser to use if the inference fails.
- ### **`per_style_options`**

  (`PerStyleOptions | None`, default: `None` ) –

  Additional parsing options per style.

Returns:

- `list[DocstringSection]` –

  A list of docstring sections.

## parse\_google

```
parse_google(
    docstring: Docstring,
    *,
    ignore_init_summary: bool = False,
    trim_doctest_flags: bool = True,
    returns_multiple_items: bool = True,
    returns_named_value: bool = True,
    returns_type_in_property_summary: bool = False,
    receives_multiple_items: bool = True,
    receives_named_value: bool = True,
    warn_unknown_params: bool = True,
    warn_missing_types: bool = True,
    warnings: bool = True,
) -> list[DocstringSection]
```

Parse a Google-style docstring.

This function iterates on lines of a docstring to build sections. It then returns this list of sections.

Parameters:

- ### **`docstring`**

  (`Docstring`) –

  The docstring to parse.
- ### **`ignore_init_summary`**

  (`bool`, default: `False` ) –

  Whether to ignore the summary in `__init__` methods' docstrings.
- ### **`trim_doctest_flags`**

  (`bool`, default: `True` ) –

  Whether to remove doctest flags from Python example blocks.
- ### **`returns_multiple_items`**

  (`bool`, default: `True` ) –

  Whether to parse multiple items in `Yields` and `Returns` sections. When true, each item's continuation lines must be indented. When false (single item), no further indentation is required.
- ### **`returns_named_value`**

  (`bool`, default: `True` ) –

  Whether to parse `Yields` and `Returns` section items as name and description, rather than type and description. When true, type must be wrapped in parentheses: `(int): Description.`. Names are optional: `name (int): Description.`. When false, parentheses are optional but the items cannot be named: `int: Description`.
- ### **`receives_multiple_items`**

  (`bool`, default: `True` ) –

  Whether to parse multiple items in `Receives` sections. When true, each item's continuation lines must be indented. When false (single item), no further indentation is required.
- ### **`receives_named_value`**

  (`bool`, default: `True` ) –

  Whether to parse `Receives` section items as name and description, rather than type and description. When true, type must be wrapped in parentheses: `(int): Description.`. Names are optional: `name (int): Description.`. When false, parentheses are optional but the items cannot be named: `int: Description`.
- ### **`returns_type_in_property_summary`**

  (`bool`, default: `False` ) –

  Whether to parse the return type of properties at the beginning of their summary: `str: Summary of the property`.
- ### **`warn_unknown_params`**

  (`bool`, default: `True` ) –

  Warn about documented parameters not appearing in the signature.
- ### **`warn_missing_types`**

  (`bool`, default: `True` ) –

  Warn about missing types/annotations for parameters, return values, etc.
- ### **`warnings`**

  (`bool`, default: `True` ) –

  Whether to log warnings at all.

Returns:

- `list[DocstringSection]` –

  A list of docstring sections.

## parse\_numpy

```
parse_numpy(
    docstring: Docstring,
    *,
    ignore_init_summary: bool = False,
    trim_doctest_flags: bool = True,
    warn_unknown_params: bool = True,
    warn_missing_types: bool = True,
    warnings: bool = True,
) -> list[DocstringSection]
```

Parse a Numpydoc-style docstring.

This function iterates on lines of a docstring to build sections. It then returns this list of sections.

Parameters:

- ### **`docstring`**

  (`Docstring`) –

  The docstring to parse.
- ### **`ignore_init_summary`**

  (`bool`, default: `False` ) –

  Whether to ignore the summary in `__init__` methods' docstrings.
- ### **`trim_doctest_flags`**

  (`bool`, default: `True` ) –

  Whether to remove doctest flags from Python example blocks.
- ### **`warn_unknown_params`**

  (`bool`, default: `True` ) –

  Warn about documented parameters not appearing in the signature.
- ### **`warn_missing_types`**

  (`bool`, default: `True` ) –

  Warn about missing types/annotations for parameters, return values, etc.
- ### **`warnings`**

  (`bool`, default: `True` ) –

  Whether to log warnings at all.

Returns:

- `list[DocstringSection]` –

  A list of docstring sections.

## parse\_sphinx

```
parse_sphinx(
    docstring: Docstring,
    *,
    warn_unknown_params: bool = True,
    warn_missing_types: bool = True,
    warnings: bool = True,
) -> list[DocstringSection]
```

Parse a Sphinx-style docstring.

Parameters:

- ### **`docstring`**

  (`Docstring`) –

  The docstring to parse.
- ### **`warn_unknown_params`**

  (`bool`, default: `True` ) –

  Warn about documented parameters not appearing in the signature.
- ### **`warn_missing_types`**

  (`bool`, default: `True` ) –

  Warn about missing types or annotations.
- ### **`warnings`**

  (`bool`, default: `True` ) –

  Whether to log warnings at all.

Returns:

- `list[DocstringSection]` –

  A list of docstring sections.

## DocstringStyle

```
DocstringStyle = Literal[
    "google", "numpy", "sphinx", "auto"
]
```

The supported docstring styles (literal values of the Parser enumeration).

## **Parser options**

## DocstringOptions

```
DocstringOptions = (
    GoogleOptions
    | NumpyOptions
    | SphinxOptions
    | AutoOptions
)
```

The options for each docstring style.

## GoogleOptions

```
GoogleOptions(
    *,
    ignore_init_summary: bool = ...,
    trim_doctest_flags: bool = ...,
    returns_multiple_items: bool = ...,
    returns_named_value: bool = ...,
    returns_type_in_property_summary: bool = ...,
    receives_multiple_items: bool = ...,
    receives_named_value: bool = ...,
    warn_unknown_params: bool = ...,
    warn_missing_types: bool = ...,
    warnings: bool = ...,
)
```

Bases: `TypedDict`

```

              flowchart TD
              griffe.GoogleOptions[GoogleOptions]

              

              click griffe.GoogleOptions href "" "griffe.GoogleOptions"
            
```

Options for parsing Google-style docstrings.

Parameters:

- ### **`ignore_init_summary`**

  (`bool`, default: `...` ) –

  Whether to ignore the summary in `__init__` methods' docstrings.
- ### **`trim_doctest_flags`**

  (`bool`, default: `...` ) –

  Whether to remove doctest flags from Python example blocks.
- ### **`returns_multiple_items`**

  (`bool`, default: `...` ) –

  Whether to parse multiple items in `Yields` and `Returns` sections.
- ### **`returns_named_value`**

  (`bool`, default: `...` ) –

  Whether to parse `Yields` and `Returns` section items as name and description, rather than type and description.
- ### **`returns_type_in_property_summary`**

  (`bool`, default: `...` ) –

  Whether to parse the return type of properties at the beginning of their summary.
- ### **`receives_multiple_items`**

  (`bool`, default: `...` ) –

  Whether to parse multiple items in `Receives` sections.
- ### **`receives_named_value`**

  (`bool`, default: `...` ) –

  Whether to parse `Receives` section items as name and description, rather than type and description.
- ### **`warn_unknown_params`**

  (`bool`, default: `...` ) –

  Whether to warn about unknown parameters.
- ### **`warn_missing_types`**

  (`bool`, default: `...` ) –

  Whether to warn about missing types/annotations for parameters, return values, etc.
- ### **`warnings`**

  (`bool`, default: `...` ) –

  Whether to issue warnings for parsing issues.

## NumpyOptions

```
NumpyOptions(
    *,
    ignore_init_summary: bool = ...,
    trim_doctest_flags: bool = ...,
    warn_unknown_params: bool = ...,
    warn_missing_types: bool = ...,
    warnings: bool = ...,
)
```

Bases: `TypedDict`

```

              flowchart TD
              griffe.NumpyOptions[NumpyOptions]

              

              click griffe.NumpyOptions href "" "griffe.NumpyOptions"
            
```

Options for parsing Numpydoc-style docstrings.

Parameters:

- ### **`ignore_init_summary`**

  (`bool`, default: `...` ) –

  Whether to ignore the summary in `__init__` methods' docstrings.
- ### **`trim_doctest_flags`**

  (`bool`, default: `...` ) –

  Whether to remove doctest flags from Python example blocks.
- ### **`warn_unknown_params`**

  (`bool`, default: `...` ) –

  Whether to warn about unknown parameters.
- ### **`warn_missing_types`**

  (`bool`, default: `...` ) –

  Whether to warn about missing types/annotations for parameters, return values, etc.
- ### **`warnings`**

  (`bool`, default: `...` ) –

  Whether to issue warnings for parsing issues.

## SphinxOptions

```
SphinxOptions(
    *,
    warn_unknown_params: bool = ...,
    warn_missing_types: bool = ...,
    warnings: bool = ...,
)
```

Bases: `TypedDict`

```

              flowchart TD
              griffe.SphinxOptions[SphinxOptions]

              

              click griffe.SphinxOptions href "" "griffe.SphinxOptions"
            
```

Options for parsing Sphinx-style docstrings.

Parameters:

- ### **`warn_unknown_params`**

  (`bool`, default: `...` ) –

  Whether to warn about unknown parameters.
- ### **`warn_missing_types`**

  (`bool`, default: `...` ) –

  Whether to warn about missing types or annotations.
- ### **`warnings`**

  (`bool`, default: `...` ) –

  Whether to issue warnings for parsing issues.

## AutoOptions

```
AutoOptions(
    *,
    method: DocstringDetectionMethod = ...,
    style_order: list[Parser]
    | list[DocstringStyle]
    | None = ...,
    default: Parser | DocstringStyle | None = ...,
    per_style_options: PerStyleOptions | None = ...,
)
```

Bases: `TypedDict`

```

              flowchart TD
              griffe.AutoOptions[AutoOptions]

              

              click griffe.AutoOptions href "" "griffe.AutoOptions"
            
```

Options for Auto-style docstrings.

Parameters:

- ### **`method`**

  (`DocstringDetectionMethod`, default: `...` ) –

  The method to use to infer the parser.
- ### **`style_order`**

  (`list[Parser] | list[DocstringStyle] | None`, default: `...` ) –

  The order of styles to try when inferring the parser.
- ### **`default`**

  (`Parser | DocstringStyle | None`, default: `...` ) –

  The default parser to use if the inference fails.
- ### **`per_style_options`**

  (`PerStyleOptions | None`, default: `...` ) –

  Additional parsing options per style.

## PerStyleOptions

```
PerStyleOptions(
    *,
    google: GoogleOptions = ...,
    numpy: NumpyOptions = ...,
    sphinx: SphinxOptions = ...,
)
```

Bases: `TypedDict`

```

              flowchart TD
              griffe.PerStyleOptions[PerStyleOptions]

              

              click griffe.PerStyleOptions href "" "griffe.PerStyleOptions"
            
```

Per-style options for docstring parsing.

Parameters:

- ### **`google`**

  (`GoogleOptions`, default: `...` ) –

  Options for Google-style docstrings.
- ### **`numpy`**

  (`NumpyOptions`, default: `...` ) –

  Options for Numpy-style docstrings.
- ### **`sphinx`**

  (`SphinxOptions`, default: `...` ) –

  Options for Sphinx-style docstrings.

## **Advanced API**

## Parser

Bases: `StrEnum`

```

              flowchart TD
              griffe.Parser[Parser]

              

              click griffe.Parser href "" "griffe.Parser"
            
```

Enumeration of the different docstring parsers.

Attributes:

- **`auto`** –

  Infer docstring parser.
- **`google`** –

  Google-style docstrings parser.
- **`numpy`** –

  Numpydoc-style docstrings parser.
- **`sphinx`** –

  Sphinx-style docstrings parser.

### auto

```
auto = 'auto'
```

Infer docstring parser.

### google

```
google = 'google'
```

Google-style docstrings parser.

### numpy

```
numpy = 'numpy'
```

Numpydoc-style docstrings parser.

### sphinx

```
sphinx = 'sphinx'
```

Sphinx-style docstrings parser.

## parsers

```
parsers: dict[
    Parser, Callable[[Docstring], list[DocstringSection]]
] = {
    Parser.auto: parse_auto,
    Parser.google: parse_google,
    Parser.sphinx: parse_sphinx,
    Parser.numpy: parse_numpy,
}
```

## parse\_docstring\_annotation

```
parse_docstring_annotation(
    annotation: str,
    docstring: Docstring,
    log_level: LogLevel = error,
) -> str | Expr
```

Parse a string into a true name or expression that can be resolved later.

Parameters:

- ### **`annotation`**

  (`str`) –

  The annotation to parse.
- ### **`docstring`**

  (`Docstring`) –

  The docstring in which the annotation appears. The docstring's parent is accessed to bind a resolver to the resulting name/expression.
- ### **`log_level`**

  (`LogLevel`, default: `error` ) –

  Log level to use to log a message.

Returns:

- `str | Expr` –

  The string unchanged, or a new name or expression.

## parse\_docstring\_signature

```
parse_docstring_signature(
    signature: str,
    docstring: Docstring,
    log_level: LogLevel = error,
) -> str | Expr
```

Parse a signature as a resolvable call expression, or keep its original text.

Parameters:

- ### **`annotation`**

  –

  The signature to parse.
- ### **`docstring`**

  (`Docstring`) –

  The docstring in which the signature appears. The docstring's parent is accessed to bind a resolver to the resulting name/expression.
- ### **`log_level`**

  (`LogLevel`, default: `error` ) –

  Log level to use to log a message.

Returns:

- `str | Expr` –

  The string unchanged, or a new expression.

## docstring\_warning

```
docstring_warning(
    docstring: Docstring,
    offset: int,
    message: str,
    log_level: LogLevel = warning,
) -> None
```

Log a warning when parsing a docstring.

This function logs a warning message by prefixing it with the filepath and line number.

Parameters:

- ### **`docstring`**

  (`Docstring`) –

  The docstring object.
- ### **`offset`**

  (`int`) –

  The offset in the docstring lines.
- ### **`message`**

  (`str`) –

  The message to log.

Returns:

- `None` –

  A function used to log parsing warnings if `name` was passed, else none.

## DocstringDetectionMethod

```
DocstringDetectionMethod = Literal[
    "heuristics", "max_sections"
]
```

The supported methods to infer docstring styles.

## infer\_docstring\_style

```
infer_docstring_style(
    docstring: Docstring,
    *,
    method: DocstringDetectionMethod = "heuristics",
    style_order: list[Parser]
    | list[DocstringStyle]
    | None = None,
    default: Parser | DocstringStyle | None = None,
    per_style_options: PerStyleOptions | None = None,
) -> tuple[Parser | None, list[DocstringSection] | None]
```

Infer the parser to use for the docstring.

The 'heuristics' method uses regular expressions. The 'max\_sections' method parses the docstring with all parsers specified in `style_order` and returns the one who parsed the most sections.

If heuristics fail, the `default` parser is returned. If multiple parsers parsed the same number of sections, `style_order` is used to decide which one to return. The `default` parser is never used with the 'max\_sections' method.

Additional options are parsed to the detected parser, if any.

Parameters:

- ### **`docstring`**

  (`Docstring`) –

  The docstring to parse.
- ### **`method`**

  (`DocstringDetectionMethod`, default: `'heuristics'` ) –

  The method to use to infer the parser.
- ### **`style_order`**

  (`list[Parser] | list[DocstringStyle] | None`, default: `None` ) –

  The order of the styles to try when inferring the parser.
- ### **`default`**

  (`Parser | DocstringStyle | None`, default: `None` ) –

  The default parser to use if the inference fails.
- ### **`per_style_options`**

  (`PerStyleOptions | None`, default: `None` ) –

  Additional parsing options per style.

Returns:

- `tuple[Parser | None, list[DocstringSection] | None]` –

  The inferred parser, and optionally parsed sections (when method is 'max\_sections').
