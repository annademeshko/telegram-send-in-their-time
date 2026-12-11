import Foundation
func cal(_ id: String) -> Calendar { var c = Calendar(identifier: .gregorian); c.timeZone = TimeZone(identifier: id)!; return c }
func date(_ c: Calendar, _ y: Int, _ m: Int, _ d: Int, _ h: Int, _ n: Int) -> Date { c.date(from: DateComponents(year:y,month:m,day:d,hour:h,minute:n,second:0))! }
func parts(_ c: Calendar, _ date: Date) -> [Int] { let p=c.dateComponents([.year,.month,.day,.hour,.minute],from:date);return [p.year!,p.month!,p.day!,p.hour!,p.minute!] }
let local=cal("Europe/Kaliningrad"), ny=cal("America/New_York"), tokyo=cal("Asia/Tokyo")
let original=date(local,2026,12,12,20,45)
precondition(parts(ny,original)==[2026,12,12,13,45]);print("PASS zone choice preserves timestamp: \(Int(original.timeIntervalSince1970))")
let morning=date(ny,2026,12,12,9,0)
precondition(parts(local,morning)==[2026,12,12,16,0]);print("PASS Their time 09:00 -> My time 16:00")
let changed=date(local,2026,12,12,17,0)
precondition(parts(ny,changed)==[2026,12,12,10,0]);print("PASS My time 17:00 -> Their time 10:00")
let nextDay=date(tokyo,2026,12,13,1,0)
precondition(parts(local,nextDay)==[2026,12,12,18,0]);print("PASS remote date crosses midnight, local calendar day remains 12 Dec")
let spring=date(ny,2027,3,14,9,0)
precondition(parts(local,spring)==[2027,3,14,15,0]);print("PASS DST changes conversion from +7h to +6h")
