# Page title

Say in one or two sentences what the reader will know or decide after this page. No "Purpose" or "Who should read this".

<!-- Copy only the blocks you need. Paths assume a page in docs/<section>/. -->

## Boxes for two or three options

Colours: `--ok` green, `--warn` amber, `--bad` red, `--info` blue. Add `pb-outcomes--two` for two boxes.

<div class="pb-outcomes" markdown>
<div class="pb-outcome pb-outcome--ok" markdown><div class="pb-outcome__title">Title</div><span class="pb-outcome__meta">Short extra line</span><p markdown="span">One or two sentences.</p></div>
<div class="pb-outcome pb-outcome--warn" markdown><div class="pb-outcome__title">Title</div><p markdown="span">One or two sentences.</p></div>
<div class="pb-outcome pb-outcome--bad" markdown><div class="pb-outcome__title">Title</div><p markdown="span">One or two sentences.</p></div>
</div>

## Steps from left to right

<ol class="pb-flow pb-flow--numbered" markdown>
<li markdown="span"><strong>First</strong>What happens</li>
<li class="pb-flow__accent" markdown="span"><strong>Second</strong>The step this page is about</li>
<li markdown="span"><strong>Third</strong>What happens</li>
</ol>

## Questions with an exit

<ol class="pb-gates" markdown>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Is it usable?</strong>What you check</div><div class="pb-exit pb-exit--warn" markdown="span">No: what happens then</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Is it allowed?</strong>What you check</div><div class="pb-exit pb-exit--bad" markdown="span">No: stop</div></li>
</ol>

## Score bands

<div class="pb-bands" style="--pb-bands: 4fr 3fr 3fr" markdown>
<div class="pb-band pb-band--bad" markdown="span"><span class="pb-band__range">0 to 40</span><strong>Refuse</strong>Short text</div>
<div class="pb-band pb-band--warn" markdown="span"><span class="pb-band__range">40 to 70</span><strong>Not sure</strong>Short text</div>
<div class="pb-band pb-band--ok" markdown="span"><span class="pb-band__range">70 to 100</span><strong>Pass</strong>Short text</div>
</div>

## Pictures

Classes: `--three`, `--four`, `--pair` (two small ones), `--two` (two wide ones).

<div class="pb-figs pb-figs--pair" markdown>
<figure class="pb-fig" markdown>
![Say what the picture shows, for people who cannot see it](../assets/images/present-print.svg){ width="200" height="240" }
<figcaption><strong>Title</strong>One short line.</figcaption>
</figure>
</div>

## A table with coloured cells

Cell classes: `pb-c-ok`, `pb-c-warn`, `pb-c-bad`, `pb-c-main`, `pb-c-help`. The text must make sense without the colour.

<div class="pb-grid-table" markdown>

| | Case A | Case B |
|---|---|---|
| **Live** | Continue { .pb-c-ok } | Review { .pb-c-warn } |

</div>

## A chart

Draw it in `tools/draw_charts.py`. Say "Simulated" or name the formula in the caption.

<figure class="pb-chart">
<p class="pb-chart__title">What the chart shows</p>
<div class="pb-chart__plot">
--8<-- "retries.svg"
</div>
<figcaption>Simulated, or the formula, or the source.</figcaption>
</figure>

## Messages between systems

`ab` is from the first lane to the second, `cb` from the third to the second. `a` or `b` alone is work inside one lane.

<div class="pb-seq">
<div class="pb-seq__lanes"><span>App</span><span>Your backend</span><span>Service</span></div>
<ol class="pb-seq__msgs">
<li class="ab">Request</li>
<li class="b">Own work</li>
<li class="ba">Answer</li>
</ol>
</div>

## Dates

<ol class="pb-timeline">
<li><time>2025</time><span>What happened</span></li>
<li class="is-next"><time>Next</time><span>What is planned</span></li>
</ol>

!!! warning "One note per page at most"
    Use it for the mistake that really hurts.

<div class="pb-next" markdown>
[Where to go next](../basics/faq.md)
</div>
