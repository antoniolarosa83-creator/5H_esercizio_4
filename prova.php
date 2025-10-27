<!DOCTYPE html>

<html>

<body>

<?php

class MyClass {

    private $number;
    private $number_2;

    public function __construct() {
        $this->number = 1;
        $this->number_2 = 3;
    }

    public function add1() {
        $this->number++;
    }

    public function add1_2() {
        $this->number_2++;
    }

    public function getNumber() {
        return $this->number;
    }

    public function getNumber_2() {
        return $this->number_2;
    }
}

$obj = new MyClass();

$obj->add1();
$obj->add1_2();

echo "The number is " . $obj->getNumber();
echo "<br>";
echo "The number_2 is " . $obj->getNumber_2();

?>

</body>

</html>
