function calculateDiscount(price, discountPercent) {
  if (price < 0 || discountPercent < 0 || discountPercent > 100) {
    throw new Error("Invalid price or discount percentage");
  }
  const discountAmount = (price * discountPercent) / 100;
  const finalPrice = price - discountAmount;
  return Number(finalPrice.toFixed(2));
}

function formatPrices(prices, discountPercent) {
  const results = [];
  for (let i = 0; i < prices.length; i++) {
    const discounted = calculateDiscount(prices[i], discountPercent);
    results.push(`$${discounted}`);
  }
  return results;
}

const samplePrices = [19.99, 45.5, 120.0];
const formatted = formatPrices(samplePrices, 15);
console.log("Formatted:", formatted);
