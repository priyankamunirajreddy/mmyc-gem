import ast, re
def remap(rule, mapping):
    """Rewrite an A. niger GPR into species gene ids.
    AND: survives only if every member maps. OR: keeps the members that map."""
    if not rule or not rule.strip(): return ""
    toks=sorted(set(re.findall(r"An\d+g\d+", rule)), key=len, reverse=True)
    if not toks: return ""
    ph={t:f"G{i}" for i,t in enumerate(toks)}
    expr=rule
    for t in toks: expr=re.sub(r"\b"+t+r"\b", ph[t], expr)
    expr=expr.replace(" and "," and ").replace(" or "," or ")
    try: tree=ast.parse(expr.strip(), mode="eval").body
    except SyntaxError: return ""
    inv={v:k for k,v in ph.items()}
    def walk(n):
        if isinstance(n, ast.Name):
            g=inv.get(n.id)
            return mapping.get(g) if g in mapping else None
        if isinstance(n, ast.BoolOp):
            parts=[walk(c) for c in n.values]
            if isinstance(n.op, ast.And):
                if any(p is None for p in parts): return None
                uniq=sorted(set(parts))
                return uniq[0] if len(uniq)==1 else "("+" and ".join(uniq)+")"
            parts=[p for p in parts if p is not None]
            if not parts: return None
            uniq=sorted(set(parts))
            return uniq[0] if len(uniq)==1 else "("+" or ".join(uniq)+")"
        return None
    r=walk(tree)
    return (r or "").strip("()") if r and r.count("(")==1 and r.startswith("(") and r.endswith(")") else (r or "")
