# rmarkdown-libs

JavaScript and CSS for the htmlwidgets in the old blog posts, copied from the R packages that rendered them in 2018–2020. Only the files the posts load are kept, plus the images their CSS references.

| Folder | From R package | Upstream library |
|---|---|---|
| `htmlwidgets/` | htmlwidgets (MIT) | — |
| `crosstalk/` | crosstalk (MIT) | — |
| `datatables-*`, `dt-core/`, `dt-ext-*` | DT (MIT) | DataTables, © SpryMedia Ltd (MIT) |
| `jquery/` | — | jQuery (MIT; see `jquery/LICENSE.txt`) |
| `leaflet*`, `Proj4Leaflet/`, `rstudio_leaflet/` | leaflet (MIT) | Leaflet and plugins, credited in that package |
| `lfx-search/`, `fuse_js/` | leaflet.extras | Leaflet search plugin and Fuse.js |

Each upstream library keeps its own license, which ships with the R package named above.
