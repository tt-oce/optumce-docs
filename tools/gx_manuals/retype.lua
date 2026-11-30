-- Keep Markdown image links so Retype resolves them against the site base URL.
function Image(image)
  local src = image.src:gsub(" ", "%%20"):gsub("%(", "%%28"):gsub("%)", "%%29")
  local width = image.attributes.width
  local attr = ""
  if width then
    local pixels = width:match("^(%d+)px$")
    if not pixels then error("Unexpected image width: " .. width) end
    attr = '{width="' .. pixels .. '"}'
  end
  return pandoc.RawInline("markdown", "![](" .. src .. ")" .. attr)
end

function Math(math)
  local value = math.text:match("^%s*(.-)%s*$")
  if math.mathtype == "DisplayMath" then
    return pandoc.RawInline("markdown", "$$\n" .. value .. "\n$$")
  end
  -- A wrapped source formula must remain in one Markdown table row.
  math.text = value:gsub("%s*\n%s*", " ")
  return math
end

-- Otherwise Pandoc drops unknown LaTeX silently when writing Markdown.
local function reject_raw(element)
  if element.format == "latex" or element.format == "tex" then
    error("Unsupported LaTeX in manual: " .. element.text:sub(1, 160))
  end
end
RawBlock = reject_raw
RawInline = reject_raw
