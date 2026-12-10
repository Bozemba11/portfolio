$bmp = [System.Drawing.Bitmap]::new('C:\Pris-Portfolio\prisca-portrait.png')
$newW = 300
$newH = [int][math]::Floor($newW * 4/3)
$cropX = [int][math]::Floor(($bmp.Width - $newW)/2)
$cropY = [int][math]::Floor(($bmp.Height - $newH)/2)
$bmpCrop = $bmp.Clone([System.Drawing.Rectangle]::new($cropX,$cropY,$newW,$newH), $bmp.PixelFormat)
$bmpCrop.Save('C:\Pris-Portfolio\prisca-portrait-passport.png')
$bmpCrop.Dispose()
$bmp.Dispose()
Write-Host 'Done - passport crop saved'