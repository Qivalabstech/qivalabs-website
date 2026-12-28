// Returns the visitor's country as seen by Vercel's edge network, for example {"country":"GB"}.
// Nothing is stored. assets/js/main.js uses it to show local prices and text.
module.exports = function (req, res) {
  res.setHeader('Cache-Control', 'private, no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  res.status(200).json({ country: req.headers['x-vercel-ip-country'] || '' });
};
