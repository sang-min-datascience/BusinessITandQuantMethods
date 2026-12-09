--[[
moodle.lua: links to Moodle activities from one place in _quarto.yml.

Write a link with the target "moodle:KEY", for example

  [Entry quiz 1](moodle:quiz1)   or   [the forum](moodle:forum)

and the filter puts in the address stored under `moodle: KEY:` in
_quarto.yml. While that address still contains the placeholder "ID" (or is
missing), the link text is shown with "(link coming soon)" instead, so
students never meet a broken link. Moodle links open in a new tab.
]]

local urls = {}

local function ready(url)
  return url ~= nil and url ~= "" and not url:match("%-ID$")
end

function Meta(meta)
  if meta.moodle then
    for k, v in pairs(meta.moodle) do urls[k] = pandoc.utils.stringify(v) end
  end
end

function Link(el)
  local key = el.target:match("^moodle:(.+)$")
  if not key then return nil end
  local url = urls[key]
  if ready(url) then
    el.target = url
    el.attributes["target"] = "_blank"
    el.attributes["rel"] = "noopener"
    el.classes:insert("moodle-link")
    return el
  end
  local inner = el.content:clone()
  inner:extend({pandoc.Space(), pandoc.Emph(pandoc.Str("(link coming soon)"))})
  return pandoc.Span(inner, {class = "moodle-pending"})
end

return {{Meta = Meta}, {Link = Link}}
