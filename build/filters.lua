-- LaTeX-only transforms: for any other output format (epub/html), leave the
-- document untouched so Divs/Spans keep their classes for CSS.
local is_latex = FORMAT:match('latex') ~= nil

-- filters.lua — chapter openers, drop caps, scene breaks
-- Transforms "# Chapter N — Title" / "# Appendix X — Title" into \bookchapter,
-- adds a drop cap to the first paragraph after each opener, and converts
-- horizontal rules into small centered scene-break rules.

local want_dropcap = false

local function latex_escape(s)
  return s:gsub("([%%&#_{}$])", "\\%1")
end

function Header(el)
  if not is_latex then return nil end
  if el.level == 1 then
    local text = pandoc.utils.stringify(el.content)
    local kind, num, title = text:match("^(Chapter) (%d+) — (.+)$")
    if not kind then
      kind, num, title = text:match("^(Appendix) (%w+) — (.+)$")
    end
    if kind then
      want_dropcap = true
      return pandoc.RawBlock('latex',
        string.format('\\bookchapter{%s}{%s}{%s}', kind, num, latex_escape(title)))
    end
    -- level-1 heading that isn't a chapter (shouldn't occur in build inputs)
    return pandoc.RawBlock('latex',
      string.format('\\bookdivision{%s}', latex_escape(text)))
  end
end

function Para(el)
  if not is_latex then return nil end
  if want_dropcap then
    want_dropcap = false
    local first = el.content[1]
    if first and first.t == 'Str' then
      local s = first.text
      local initial = s:sub(1, 1)
      -- only drop-cap a plain letter; skip quotes, italics, numerals
      if initial:match('%a') then
        local rest_word = s:sub(2)
        local macro = '\\bookdropcap'
        if initial == 'J' or initial == 'Q' then macro = '\\bookdropcapdeep' end
        local out = pandoc.List:new{
          pandoc.RawInline('latex',
            string.format('%s{%s}{%s}', macro, initial, latex_escape(rest_word)))
        }
        for i = 2, #el.content do out:insert(el.content[i]) end
        return pandoc.Para(out)
      end
    end
  end
end

function Span(el)
  if not is_latex then return nil end
  if el.classes:includes('lining') then
    local inner = pandoc.List:new{pandoc.RawInline('latex', '\\dialnums{')}
    for _, x in ipairs(el.content) do inner:insert(x) end
    inner:insert(pandoc.RawInline('latex', '}'))
    return inner
  end
end

function Div(el)
  if not is_latex then return nil end
  if el.classes:includes('pullquote') then
    local blocks = pandoc.List:new{
      pandoc.RawBlock('latex', '\\begin{bookpullquote}')
    }
    for _, b in ipairs(el.content) do blocks:insert(b) end
    blocks:insert(pandoc.RawBlock('latex', '\\end{bookpullquote}'))
    return blocks
  end
  if el.classes:includes('center') then
    local blocks = pandoc.List:new{
      pandoc.RawBlock('latex', '\\begin{center}')
    }
    for _, b in ipairs(el.content) do blocks:insert(b) end
    blocks:insert(pandoc.RawBlock('latex', '\\end{center}'))
    return blocks
  end
  if el.classes:includes('billboard') then
    local blocks = pandoc.List:new{
      pandoc.RawBlock('latex', '\\begin{billboardbox}\\billboardtext')
    }
    for _, b in ipairs(el.content) do blocks:insert(b) end
    blocks:insert(pandoc.RawBlock('latex', '\\end{billboardbox}'))
    return blocks
  end
end

function HorizontalRule()
  if not is_latex then return nil end
  return pandoc.RawBlock('latex', '\\scenebreak')
end

-- .qr images: one markdown image serves both formats — EPUB embeds the SVG,
-- print swaps it for the pre-converted vector PDF (tectonic cannot read SVG).
function Image(el)
  if not is_latex then return nil end
  if el.classes:includes('qr') then
    el.src = el.src:gsub('%.svg$', '.pdf')
    return el
  end
end
