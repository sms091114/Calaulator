<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>맞춤형 계산기</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f4f7f6;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .calculator-container {
            background-color: #ffffff;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.1);
            width: 350px;
        }
        h2 {
            text-align: center;
            color: #333;
            margin-top: 0;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #555;
        }
        select, input {
            width: 100%;
            padding: 10px;
            border: 1px solid #ccc;
            border-radius: 6px;
            box-sizing: border-box;
            font-size: 16px;
        }
        button {
            width: 100%;
            padding: 12px;
            background-color: #4CAF50;
            color: white;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            cursor: pointer;
            transition: background-color 0.2s;
        }
        button:hover {
            background-color: #45a049;
        }
        .result-box {
            margin-top: 20px;
            padding: 15px;
            background-color: #eef7ee;
            border-left: 5px solid #4CAF50;
            border-radius: 4px;
            font-size: 18px;
            font-weight: bold;
            color: #333;
            display: none;
        }
    </style>
</head>
<body>

<div class="calculator-container">
    <h2>스마트 계산기</h2>
    
    <div class="form-group">
        <label for="operation">1. 원하는 연산을 선택하세요</label>
        <select id="operation" onchange="updateLabels()">
            <option value="add">더하기 (+)</option>
            <option value="subtract">빼기 (-)</option>
            <option value="multiply">곱하기 (×)</option>
            <option value="divide">나누기 (÷)</option>
            <option value="square">제곱 (x²)</option>
        </select>
    </div>

    <div class="form-group">
        <label id="labelNum1" for="num1">첫 번째 숫자</label>
        <input type="number" id="num1" placeholder="숫자를 입력하세요">
    </div>

    <div class="form-group" id="num2Container">
        <label id="labelNum2" for="num2">두 번째 숫자</label>
        <input type="number" id="num2" placeholder="숫자를 입력하세요">
    </div>

    <button onclick="calculate()">계산하기</button>

    <div id="result" class="result-box"></div>
</div>

<script>
    // 연산 종류 변경 시 설명(Label)을 동적으로 바꾸는 함수
    function updateLabels() {
        const operation = document.getElementById("operation").value;
        const labelNum1 = document.getElementById("labelNum1");
        const labelNum2 = document.getElementById("labelNum2");
        const num2Container = document.getElementById("num2Container");

        if (operation === "add") {
            labelNum1.innerText = "더할 첫 번째 수";
            labelNum2.innerText = "더할 두 번째 수";
            num2Container.style.display = "block";
        } else if (operation === "subtract") {
            labelNum1.innerText = "기준이 되는 수 (최초 값)";
            labelNum2.innerText = "뺄 수 (차감할 값)";
            num2Container.style.display = "block";
        } else if (operation === "multiply") {
            labelNum1.innerText = "곱할 첫 번째 수";
            labelNum2.innerText = "곱할 두 번째 수";
            num2Container.style.display = "block";
        } else if (operation === "divide") {
            labelNum1.innerText = "나누어질 수 (분자)";
            labelNum2.innerText = "나눌 수 (분모)";
            num2Container.style.display = "block";
        } else if (operation === "square") {
            labelNum1.innerText = "제곱할 수 (밑)";
            // 제곱은 숫자가 하나만 필요하므로 두 번째 입력창을 숨김
            num2Container.style.display = "none";
        }
    }

    // 실제 계산을 수행하는 함수
    function calculate() {
        const operation = document.getElementById("operation").value;
        const num1 = parseFloat(document.getElementById("num1").value);
        const num2 = parseFloat(document.getElementById("num2").value);
        const resultBox = document.getElementById("result");

        // 유효성 검사
        if (isNaN(num1)) {
            alert("숫자를 입력해주세요!");
            return;
        }
        if (operation !== "square" && isNaN(num2)) {
            alert("두 번째 숫자를 입력해주세요!");
            return;
        }

        let total = 0;
        let opText = "";

        // 연산 프로세스
        switch (operation) {
            case "add":
                total = num1 + num2;
                opText = "더하기";
                break;
            case "subtract":
                total = num1 - num2;
                opText = "빼기";
                break;
            case "multiply":
                total = num1 * num2;
                opText = "곱하기";
                break;
            case "divide":
                if (num2 === 0) {
                    alert("0으로 나눌 수 없습니다!");
                    return;
                }
                total = num1 / num2;
                opText = "나누기";
                break;
            case "square":
                total = num1 * num1;
                opText = "제곱";
                break;
        }

        // 결과 출력 (한글 적용)
        if (operation === "square") {
            resultBox.innerHTML = `결과: ${num1}의 ${opText} 값은 <strong>${total}</strong>입니다.`;
        } else {
            resultBox.innerHTML = `결과: 선택하신 ${opText} 결과는 <strong>${total}</strong>입니다.`;
        }
        resultBox.style.display = "block";
    }

    // 페이지가 처음 켜졌을 때도 라벨이 맞게 세팅되도록 초기 실행
    updateLabels();
</script>

</body>
</html>
