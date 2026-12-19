
from pathlib import Path
import pymupdf as f
base=Path(r"D:\Study\University\Hoạch định nguồn lực\Đồ án\Odoo_Execution\02_demo_files")
base.mkdir(exist_ok=True)
fonts={"reg":r"C:\Windows\Fonts\arial.ttf","bold":r"C:\Windows\Fonts\arialbd.ttf"}
def create(ver, dark):
    doc=f.open(); p=doc.new_page(width=595.28,height=841.89)
    p.insert_font(fontname="ar",fontfile=fonts["reg"]); p.insert_font(fontname="ab",fontfile=fonts["bold"])
    def text(x,y,s,size=12, color=(.14,.18,.22), bold=False):
        p.insert_text((x,y),s,fontsize=size,fontname="ab" if bold else "ar",color=color)
    navy=(.08,.20,.28); teal=(.04,.49,.46); pale=(.93,.96,.96); gray=(.35,.4,.42)
    p.draw_rect(f.Rect(0,0,595,9),color=None,fill=teal)
    text(45,54,"BẢN MẪU DANH THIẾP",25,navy,True)
    text(45,79,f"S00033  •  {ver}  •  18/12/2026",12,teal,True)
    text(45,104,"ĐẠI LÝ MINH TÂM  |  ĐỒ ÁN ERP - DỮ LIỆU MÔ PHỎNG",10,gray,False)
    p.draw_line((45,120),(550,120),color=(.78,.85,.85))
    # exact 90 x 54mm trim proof, printed at 100%.
    w=90*72/25.4; h=54*72/25.4; x=(595-w)/2
    for y,label in [(174,"MẶT TRƯỚC"),(405,"MẶT SAU")]:
        text(45,y-17,label,11,gray,True)
        p.draw_rect(f.Rect(x-9,y-9,x+w+9,y+h+9),color=(.65,.72,.72),width=.6,dashes="[3 3] 0")
        p.draw_rect(f.Rect(x,y,x+w,y+h),color=None,fill=navy if dark else pale)
        if label=="MẶT TRƯỚC":
            p.draw_rect(f.Rect(x+15,y+21,x+31,y+102),color=None,fill=teal)
            color=(1,1,1) if dark else navy
            text(x+45,y+52,"MINH TÂM",24,color,True)
            text(x+45,y+73,"PRINT & PAPER",10,color,True)
            text(x+45,y+103,"Kết nối ý tưởng. In điều khác biệt.",8.5,color)
        else:
            color=(1,1,1) if dark else navy
            text(x+21,y+39,"NGUYỄN MINH",17,color,True)
            text(x+21,y+58,"Tư vấn ấn phẩm | Mô phỏng",9,color)
            p.draw_line((x+21,y+70),(x+w-21,y+70),color=teal,width=1.2)
            text(x+21,y+92,"demo.minhtam@example.com",9,color)
            text(x+21,y+109,"Cần Thơ, Việt Nam",9,color)
            text(x+21,y+132,"MẪU THỬ - KHÔNG SỬ DỤNG THƯƠNG MẠI",6.8,color,True)
    p.draw_rect(f.Rect(45,635,550,744),color=None,fill=pale)
    text(58,657,"Thông số kiểm file",13,navy,True)
    for i,s in enumerate(["Kích thước thành phẩm: 90 × 54 mm; đường nét đứt tượng trưng bleed 3 mm.",
                           "Vật liệu: Couche A3 300gsm; 5 hộp × 100 chiếc.",
                           "V02: đổi nền đậm tăng tương phản; bố cục và nội dung test giữ nguyên." if dark else "V01: nền nhạt để kiểm bố cục; bản nháp, chờ phản hồi."]):
        text(58,678+i*19,s,9,gray)
    text(45,790,"Chỉ dùng demo quy trình duyệt mẫu. Không phải hồ sơ khách hàng thực.",9,gray)
    path=base/f"S00033_Mau_danh_thiep_{ver}.pdf"; doc.save(path,garbage=4,deflate=True); doc.close()
    with f.open(path) as d:
        d[0].get_pixmap(matrix=f.Matrix(1.3,1.3)).save(base/f"proof_{ver}.png")
        assert "S00033" in d[0].get_text()
    print(path)
create("V01",False); create("V02",True)
