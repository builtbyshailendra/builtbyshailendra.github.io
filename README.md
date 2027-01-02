# Shailendra Singh · engineering portfolio

Start with [Policy Replay](https://builtbyshailendra.github.io/policy-replay/) for the £5 and £9 fare comparison or [Write Witness](https://builtbyshailendra.github.io/write-witness/) to see why a restored ticket might be duplicated. Both are synthetic experiments. The site links to the source and to a separate Kubernetes drill.

My website: https://builtbyshailendra.github.io

Everything on the desk is a real result from one of my projects, and you can move it with the mouse. The red bars come from the [Outage Museum](https://github.com/builtbyshailendra/outage-museum)'s measurements, the receipt from [Receipt, please](https://github.com/builtbyshailendra/receipt-please), the pile of dropped requests from a recording of [Drop Test](https://github.com/builtbyshailendra/drop-test), and the two answers from the test behind [200 but wrong](https://github.com/builtbyshailendra/200-but-wrong).

Drag the exhibits with a mouse. Press Escape or use **Reset desk** to put everything back. The project links also work with a keyboard or touchscreen. The site uses plain HTML, CSS and JavaScript. There is nothing to build.

The [Write Witness lab](https://builtbyshailendra.github.io/write-witness/lab.html) lets you switch between eight recorded results across backups, version changes and concurrent requests.

In [the refund drill](https://builtbyshailendra.github.io/#refund), change the failure point to compare blind retries with receipt reconciliation. These are five recorded simulations. The browser never makes a payment request. The source link is pinned to the version that produced the results.

## Check the portfolio

With Python and Playwright available, install Chromium once with `python -m playwright install chromium`. Run `python .github/check_site.py` to verify the eight demo destinations, internal anchors, touch controls and drag behavior. The check runs against a local file by default. Use `python .github/check_site.py https://builtbyshailendra.github.io/` to check the deployed page. The test verifies link targets in the page. Each demo has its own functionality and testing scope.

The contract clause is from [CUAD](https://www.atticusprojectai.org/cuad) by The Atticus Project, CC BY 4.0. The fonts are Overpass, Andika, Courier Prime, Share Tech Mono, Big Shoulders Stencil and Source Serif, under the [SIL Open Font License](fonts-license.txt). The code is under the [MIT licence](LICENSE).
