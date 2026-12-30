require "nokogiri"

source = File.read(File.join(__dir__, "sample.txt"), encoding: "UTF-8")
[Nokogiri::HTML4, Nokogiri::HTML5].each do |parser|
  doc = parser.parse(source, nil, "UTF-8")
  counts = ["table > div", "table > tbody", "p i"].map { |q| doc.css(q).length }
  puts [parser.name, *counts, doc.at_css("td").text].join(" ")
end
