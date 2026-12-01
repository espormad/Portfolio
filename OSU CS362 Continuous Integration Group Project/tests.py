import unittest
from task import conv_num, my_datetime, conv_endian


class TestCase(unittest.TestCase):

    def test1(self):
        self.assertEqual(conv_num('12345'), 12345)

    def test2(self):
        self.assertEqual(conv_num('123.45'), 123.45)

    def test3(self):
        self.assertEqual(conv_num('-123.45'), -123.45)

    def test4(self):
        self.assertEqual(conv_num('.45'), 0.45)

    def test5(self):
        self.assertEqual(conv_num('-.45'), -0.45)

    def test6(self):
        self.assertEqual(conv_num('123.'), 123.0)

    def test7(self):
        self.assertEqual(conv_num('0xAD4'), 2772)

    def test8(self):
        self.assertEqual(conv_num('-0xAD4'), -2772)

    def test9(self):
        self.assertIsNone(conv_num('0xAZ4'))

    def test10(self):
        self.assertIsNone(conv_num('12345A'))

    def test11(self):
        self.assertIsNone(conv_num('12.3.45'))

    def test12(self):
        self.assertEqual(my_datetime(0), '01-01-1970')

    def test13(self):
        self.assertEqual(my_datetime(123456789), '11-29-1973')

    def test14(self):
        self.assertEqual(my_datetime(9876543210), '12-22-2282')

    def test15(self):
        self.assertEqual(my_datetime(201653971200), '02-29-8360')

    def test16(self):
        self.assertEqual(my_datetime(86400), "01-02-1970")

    def test17(self):
        self.assertEqual(my_datetime(31536000), "01-01-1971")

    def test18(self):
        self.assertEqual(my_datetime(63072000), "01-01-1972")

    def test19(self):
        self.assertEqual(my_datetime(68169600), "02-29-1972")

    def test20(self):
        self.assertEqual(conv_endian(954786, 'big'), '0E 91 A2')

    def test21(self):
        self.assertEqual(conv_endian(954786), '0E 91 A2')

    def test22(self):
        self.assertEqual(conv_endian(-954786), '-0E 91 A2')

    def test23(self):
        self.assertEqual(conv_endian(954786, 'little'), 'A2 91 0E')

    def test24(self):
        self.assertEqual(conv_endian(-954786, 'little'), '-A2 91 0E')

    def test25(self):
        self.assertEqual(
            conv_endian(num=-954786, endian='little'),
            '-A2 91 0E'
        )

    def test26(self):
        self.assertIsNone(conv_endian(num=-954786, endian='small'))

    def test27(self):
        self.assertEqual(conv_endian(0), '00')

    def test28(self):
        self.assertEqual(conv_endian(1), '01')

    def test29(self):
        self.assertEqual(conv_endian(255), 'FF')

    def test30(self):
        self.assertEqual(conv_endian(256), '01 00')

    def test31(self):
        self.assertEqual(conv_endian(256, 'little'), '00 01')

    def test32(self):
        self.assertEqual(conv_endian(-256), '-01 00')

    def test33(self):
        self.assertEqual(conv_endian(-256, 'little'), '-00 01')

    def test34(self):
        self.assertEqual(conv_endian(65535), 'FF FF')

    def test35(self):
        self.assertEqual(conv_endian(65536), '01 00 00')

    def test36(self):
        self.assertEqual(conv_endian(65536, 'little'), '00 00 01')

    # -- Additional edge-case coverage (conv_num) --

    def test37(self):
        self.assertIsNone(conv_num(''))

    def test38(self):
        self.assertIsNone(conv_num(12345))

    def test39(self):
        self.assertIsNone(conv_num(123.45))

    def test40(self):
        self.assertIsNone(conv_num(None))

    def test41(self):
        self.assertIsNone(conv_num([]))

    def test42(self):
        self.assertIsNone(conv_num('AD4'))

    def test43(self):
        self.assertIsNone(conv_num('0x'))

    def test44(self):
        self.assertIsNone(conv_num('0xFF.02'))

    def test45(self):
        self.assertIsNone(conv_num('--5'))

    def test46(self):
        self.assertIsNone(conv_num('5-5'))

    def test47(self):
        self.assertIsNone(conv_num('.'))

    def test48(self):
        self.assertIsNone(conv_num('12a45'))

    def test49(self):
        self.assertEqual(conv_num('0Xad4'), 2772)

    def test50(self):
        self.assertEqual(conv_num('-0xFF'), -255)


if __name__ == "__main__":
    unittest.main()
