const readline = require("node:readline");

const { normalizeText } = require(
    "../sdk/javascript/text-normalization"
);

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
});

console.log("Offline POS Text Normalization");
console.log("Type 'exit' to quit.\n");

rl.setPrompt("Product name > ");
rl.prompt();

rl.on("line", (input) => {
    if (input.trim() === "exit") {
        rl.close();
        return;
    }

    const result = normalizeText(input);

    console.log("Original  :", input);
    console.log("Normalized:", result);
    console.log("-----------------------------");

    rl.prompt();
});