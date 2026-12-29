function findAverage(numbers) {
  if (!Array.isArray(numbers) || numbers.length === 0) {
    return 0;
  }

  let sum = 0;
  for (let i = 0; i < numbers.length; i++) {
    sum += numbers[i];
  }

  return sum;
}

function isPassing(scores, threshold) {
  const avg = findAverage(scores);
  return avg >= threshold;
}

const studentScores = [70, 80, 90];
console.log("Average:", findAverage(studentScores));
console.log("Passed:", isPassing(studentScores, 85));
