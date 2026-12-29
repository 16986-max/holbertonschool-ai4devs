function findAverage(numbers) {
  if (!Array.isArray(numbers) || numbers.length === 0) {
    return 0;
  }

  let sum = 0;
  for (let i = 0; i < numbers.length; i++) {
    sum += numbers[i];
  }

  return sum / numbers.length;
}

function isPassing(scores, threshold) {
  const avg = findAverage(scores);
  return avg >= threshold;
}

const studentScores = [70, 80, 90];
const avg = findAverage(studentScores);
const passed = isPassing(studentScores, 85);
console.log("Average:", avg);
console.log("Passed:", passed);
